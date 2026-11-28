#!/usr/bin/env bash
# The update-ratio pilot, unattended and in one go (docs/utd_pilot.md):
#   wait        until no other training runs on this machine (for example phase 3 in another clone): checked every
#               5 minutes, started after 15 minutes without one; --now skips the wait
#   check; stage 0 (tests; the cuboid's orientation limits are in the configs)
#   U0_smoke    the four arms once, 1 500 steps: every new code path, and the training speed of each arm
#   U1_main     HIL-SERL's 2 critics and the 10-critic ensemble at 2 and at 20 critic updates per environment step,
#               3 experts + 3 intermediates, careful operator, fixed budget of 10 000 steps: 24 runs
#   the pilot's analysis (results/utd_pilot/UTD_REPORT.md), report, plots, and an archive of the results folder for
#   the transfer: results/utd_pilot_results_<date>.tgz (+ .sha256).
# Side by side: 2 runs on a GPU with at least 20 GB, else 1 (pass --parallel N to choose). Each run is scored right
# after training and pruned to the checkpoints its result needs. A run that crashes or diverges is retrained once
# from scratch (the diverged first attempt is archived and counted). Nothing waits for a person; every step records
# its outcome (results/utd_pilot/RUN_STATUS.md). Never pushes anything (the repository is public, the results are
# not). Resumable: run it again after an interruption. A lock (runs/utd_pilot/.pipeline.lock) makes a second copy
# exit at once, so tools/utd_pilot_watchdog.sh can relaunch it safely.
#
# Use its own clone (never a folder where another study is running: a pull there would change that study's code).
#
#   bash tools/run_utd_pilot_unattended.sh          # start in the background and return
#   bash tools/run_utd_pilot_unattended.sh --now    # ... without waiting for other trainings to end
#   bash tools/utd_pilot_watchdog.sh                # optional: relaunch it if it dies before it finished
#   tail -f runs/utd_pilot/pipeline.out             # watch it
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${REPO}"
ROOT="runs/utd_pilot"
RES="results/utd_pilot"
if [ "${1:-}" != "--here" ]; then
    mkdir -p "${ROOT}"
    LOG="${ROOT}/pipeline.out"
    INHIBIT=()
    if command -v systemd-inhibit >/dev/null 2>&1 \
            && systemd-inhibit --what=sleep:idle --who="AQI utd pilot" --why="probe" true >/dev/null 2>&1; then
        INHIBIT=(systemd-inhibit --what=sleep:idle --who="AQI utd pilot" --why="unattended training run" --mode=block)
    fi
    nohup setsid "${INHIBIT[@]}" bash "$0" --here "$@" >> "${LOG}" 2>&1 < /dev/null &
    echo "started in the background (pid $!), $([ ${#INHIBIT[@]} -gt 0 ] && echo 'sleep blocked while it runs' || echo 'no sleep inhibitor available: keep the machine awake')"
    echo "log:     ${REPO}/${LOG}"
    echo "status:  ${REPO}/${RES}/RUN_STATUS.md"
    exit 0
fi
shift
NOW=0
PASS=()
for a in "$@"; do
    if [ "${a}" = "--now" ]; then NOW=1; else PASS+=("${a}"); fi
done
say() { echo "[utd] $(date -Is) $*"; }
mkdir -p "${ROOT}"
# one pipeline at a time: a second copy (a relaunch while the first still runs) exits here
exec 9> "${ROOT}/.pipeline.lock"
if ! flock -n 9; then say "another utd-pilot pipeline holds ${ROOT}/.pipeline.lock: not starting a second one"; exit 0; fi
say "on $(hostname), commit $(git rev-parse --short HEAD)"
# ---- wait until no other training runs on this machine (its processes name another folder than this clone)
others() {
    pgrep -af "train_aqi_rlpd.py|train_hiril.py|run_campaign.py|synthetic_suite.py|eval_ruler.py" 2>/dev/null \
        | grep -v -F "${REPO}/" | grep -v -e "pgrep" || true
}
if [ "${NOW}" -ne 1 ]; then
    idle=0
    while [ "${idle}" -lt 3 ]; do
        o="$(others)"
        if [ -z "${o}" ]; then
            idle=$((idle + 1))
            rm -f "${ROOT}/WAITING.md"
        else
            [ "${idle}" -gt 0 ] || [ ! -f "${ROOT}/WAITING.md" ] && say "another training runs on this machine: waiting (checked every 5 min)"
            idle=0
            { echo "# Waiting for another training to end"; echo; echo "Checked $(date -Is). Processes:"; echo
              echo '```'; echo "${o}" | cut -c1-200 | head -20; echo '```'
              echo; echo "Starts 15 minutes after the last of them ended (or restart with --now)."; } > "${ROOT}/WAITING.md"
        fi
        [ "${idle}" -lt 3 ] && sleep 300
    done
    say "no other training for 15 minutes: starting"
fi
PY="./.venv/bin/python"
if [ ! -x "${PY}" ]; then
    say "no .venv: running tools/setup_workstation.sh"
    bash tools/setup_workstation.sh || say "setup reported a problem; trying to run anyway"
fi
if [ ! -x "${PY}" ]; then say "still no .venv/bin/python: nothing can run"; exit 2; fi
git diff --quiet HEAD -- examples serl_launcher franka_sim || say "WARNING: local changes in the training code (git diff HEAD)"
# ---- side by side: 2 on a GPU with >= 20 GB, else 1 (a --parallel N given on the command line wins: it comes last)
PAR=1
MEM="$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits 2>/dev/null | head -1 | tr -dc '0-9')"
if [ -n "${MEM}" ] && [ "${MEM}" -ge 20000 ]; then PAR=2; fi
say "GPU memory ${MEM:-unknown} MiB: ${PAR} run(s) side by side unless --parallel is given"
"${PY}" -u examples/synthetic_suite.py --suite utd --root "${ROOT}" --results "${RES}" all \
    --parallel "${PAR}" --port_base 6300 ${PASS[@]+"${PASS[@]}"}
RC=$?
say "finished (exit ${RC}; 1 = finished with recorded warnings, see ${RES}/RUN_STATUS.md)"
cp "${ROOT}/pipeline.out" "${RES}/" 2>/dev/null || true
# the results folder as one archive for the transfer (no checkpoints or demonstrations are in it)
ARCH="results/utd_pilot_results_$(date +%Y%m%d_%H%M).tgz"
if tar czf "${ARCH}" -C results utd_pilot 2>/dev/null; then
    sha256sum "${ARCH}" > "${ARCH}.sha256"
    say "archive ${ARCH} ($(du -h "${ARCH}" | cut -f1)), sha256 in ${ARCH}.sha256"
else
    say "WARNING: could not write ${ARCH}"
fi
exit 0
