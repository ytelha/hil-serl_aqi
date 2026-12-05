#!/usr/bin/env bash
# Phase 4 of the extension study, unattended and in one go (docs/extension_phase4.md):
#   wait        until no other training runs on this machine (checked every 5 minutes, started after 15 minutes
#               without one); --now skips the wait
#   inputs      phase 3's operators, demonstrations and ruler (X1_careless), copied from --source and checked by hash;
#               without them nothing trains (every phase-4 run pairs with phase 3's runs by operator and seed)
#   check; stage 0 (tests; the hex orientation limits copied from phase 3)
#   Y_smoke     8 runs, 6 000 steps: the temperature limit and the operator-time controller applied as configured
#               (if not, the main campaign does not run); Y3's re-weighting and outcome filter, Y4's mask-free and
#               Y5's 20-update ensembles once each (not gating)
#   Y1_careless 7 arms x 6 operators x 2 seeds = 84 runs, fixed budget 20 000 steps
#   Y2_careful  the careful twin: 1 arm x 12 = 12 runs, on Y1's inputs
#   the sampled-action test of the end checkpoints (ruler only, no training), an interim phase-4 report (Q1-Q4)
#   Y3_no_imitation  grading and the full method without imitation: 6 arms x 12 = 72 runs, on Y1's inputs
#               (Y1's keepall and asks-ctrl are the references), then a second interim report (Q1-Q6)
#   Y4_mask     the Bernoulli mask at 0.7 and switched off (ensemble, asking): 4 arms x 12 = 48 runs, on Y1's
#               inputs (Y1's keepall and asks-ctrl are the 0.8 level), then a third interim report (Q1-Q6, Q8)
#   Y5_update_rate  2, 5, 10 and 20 critic updates per step for two critics and the ensemble: 7 arms x 12 = 84 runs,
#               on Y1's inputs (Y1's keepall is the ensemble at 2); the slow rates last, a 20-update run takes hours
#   the phase-4 analysis with phase 3's runs as references (results/phase4/PHASE4_REPORT.md), report, plots, and an
#   archive of the results folder for the transfer: results/phase4_results_<date>.tgz (+ .sha256). About 13 days.
# Side by side: 2 runs on a GPU with at least 20 GB, else 1 (pass --parallel N to choose). Each run is scored right
# after training and pruned to the checkpoints its result needs. A run that crashes or diverges is retrained once
# from scratch. Nothing waits for a person; every step records its outcome (results/phase4/RUN_STATUS.md). Never
# pushes anything (the repository is public, the results are not). Resumable: run it again after an interruption (the
# source given at the first start is remembered in runs/phase4/SOURCE). A lock (runs/phase4/.pipeline.lock) makes a
# second copy exit at once, so tools/phase4_watchdog.sh can relaunch it safely. Phase 3's folder is only read.
#
# Use its own clone (never a folder where another study is running: a pull there would change that study's code).
#
#   bash tools/run_phase4_unattended.sh --source <phase 3's clone>/runs/phase3     # start in the background
#   bash tools/run_phase4_unattended.sh --source <...> --now                         # ... without waiting
#   bash tools/phase4_watchdog.sh                    # optional: relaunch it if it dies before it finished
#   tail -f runs/phase4/pipeline.out                 # watch it
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${REPO}"
ROOT="runs/phase4"
RES="results/phase4"
if [ "${1:-}" != "--here" ]; then
    mkdir -p "${ROOT}"
    LOG="${ROOT}/pipeline.out"
    INHIBIT=()
    if command -v systemd-inhibit >/dev/null 2>&1 \
            && systemd-inhibit --what=sleep:idle --who="AQI phase 4" --why="probe" true >/dev/null 2>&1; then
        INHIBIT=(systemd-inhibit --what=sleep:idle --who="AQI phase 4" --why="unattended training run" --mode=block)
    fi
    nohup setsid "${INHIBIT[@]}" bash "$0" --here "$@" >> "${LOG}" 2>&1 < /dev/null &
    echo "started in the background (pid $!), $([ ${#INHIBIT[@]} -gt 0 ] && echo 'sleep blocked while it runs' || echo 'no sleep inhibitor available: keep the machine awake')"
    echo "log:     ${REPO}/${LOG}"
    echo "status:  ${REPO}/${RES}/RUN_STATUS.md"
    exit 0
fi
shift
NOW=0
SOURCE=""
PASS=()
while [ $# -gt 0 ]; do
    case "$1" in
        --now) NOW=1 ;;
        --source) SOURCE="${2:-}"; shift ;;
        --source=*) SOURCE="${1#--source=}" ;;
        *) PASS+=("$1") ;;
    esac
    shift
done
say() { echo "[phase4] $(date -Is) $*"; }
mkdir -p "${ROOT}"
# one pipeline at a time: a second copy (a relaunch while the first still runs) exits here
exec 9> "${ROOT}/.pipeline.lock"
if ! flock -n 9; then say "another phase-4 pipeline holds ${ROOT}/.pipeline.lock: not starting a second one"; exit 0; fi
say "on $(hostname), commit $(git rev-parse --short HEAD)"
# ---- phase 3's root: given now, or remembered from the first start
if [ -n "${SOURCE}" ]; then
    SOURCE="$(cd "${SOURCE}" 2>/dev/null && pwd || echo "${SOURCE}")"
    echo "${SOURCE}" > "${ROOT}/SOURCE"
elif [ -f "${ROOT}/SOURCE" ]; then
    SOURCE="$(cat "${ROOT}/SOURCE")"
fi
if [ -z "${SOURCE}" ] || [ ! -d "${SOURCE}/X1_careless/operators" ]; then
    say "phase 3's root not found (${SOURCE:-none given}): pass --source <phase 3's clone>/runs/phase3"
    { echo "# Phase 4 not started"; echo; echo "$(date -Is): phase 3's root (with X1_careless/operators) was not found"
      echo "(${SOURCE:-no --source given}). Start again with"
      echo "bash tools/run_phase4_unattended.sh --source <phase 3's clone>/runs/phase3"; } > "${ROOT}/NOT_STARTED.md"
    exit 2
fi
rm -f "${ROOT}/NOT_STARTED.md"
say "phase 3's root: ${SOURCE} (only read)"
# ---- wait until no other training runs on this machine (its processes name another folder than this clone)
others() {
    pgrep -af "train_aqi_rlpd.py|train_hiril.py|run_campaign.py|synthetic_suite.py|eval_ruler.py|sampled_ruler.py" \
        2>/dev/null | grep -v -F "${REPO}/" | grep -v -e "pgrep" || true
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
"${PY}" -u examples/synthetic_suite.py --suite phase4 --root "${ROOT}" --results "${RES}" all \
    --source "${SOURCE}" --parallel "${PAR}" --port_base 6500 ${PASS[@]+"${PASS[@]}"}
RC=$?
say "finished (exit ${RC}; 1 = finished with recorded warnings, 2 = stopped, see ${RES}/RUN_STATUS.md)"
cp "${ROOT}/pipeline.out" "${RES}/" 2>/dev/null || true
# the results folder as one archive for the transfer (no checkpoints or demonstrations are in it)
ARCH="results/phase4_results_$(date +%Y%m%d_%H%M).tgz"
if tar czf "${ARCH}" -C results phase4 2>/dev/null; then
    sha256sum "${ARCH}" > "${ARCH}.sha256"
    say "archive ${ARCH} ($(du -h "${ARCH}" | cut -f1)), sha256 in ${ARCH}.sha256"
else
    say "WARNING: could not write ${ARCH}"
fi
exit 0
