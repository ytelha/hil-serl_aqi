#!/usr/bin/env bash
# The sampled-action ruler test, unattended (docs/sampled_ruler.md): scores finished phase-3 policies with their most
# likely action and with sampled actions, from the ruler's poses and from training's own starts. No training.
#   wait        until no other training runs on this machine (checked every 5 minutes, started after 15 minutes
#               without one); --now skips the wait
#   tests       the ones this tool needs; a failure stops it before anything is scored
#   run         preflight (a recorded score must come out the same), then everything; resumable, one retry
#   report      results/sampled_ruler/SAMPLED_RULER_REPORT.md, and an archive for the transfer:
#               results/sampled_ruler_<date>.tgz (+ .sha256), with every raw trial and no checkpoints
# The source folder (a finished phase-3 root) is only read: the tool writes to runs/sampled_ruler and
# results/sampled_ruler of THIS clone. Use a clone of its own, never the folder the source lies in. Never pushes
# anything. Safe to start again at any time (also from @reboot): a lock stops a second copy, scored combinations are
# kept, and a finished test is not repeated.
#
#   bash tools/run_sampled_ruler_unattended.sh --source <clone>/runs/phase3                # in the background
#   bash tools/run_sampled_ruler_unattended.sh --source <clone>/runs/phase3 --then-pilot   # ... then the update-ratio
#                                       pilot and its watchdog (docs/utd_pilot.md), whatever the test's outcome
#   other options: --now, --parallel N (default: 4 ruler processes with >= 20 GB of GPU memory, else 1), and any
#   option of `examples/sampled_ruler.py run`
#
# Another study (Dec 2026: every arm of phase 4, after its campaign; docs/sampled_ruler.md) through the environment:
# SAMPLED_STUDY (default phase3), SAMPLED_ROOT (runs/sampled_ruler), SAMPLED_RESULTS (results/sampled_ruler), and
# SAMPLED_COPY_FROM: a folder copied to SAMPLED_ROOT before the first start, so that what it scored is kept.
#   SAMPLED_STUDY=phase4-all SAMPLED_ROOT=runs/phase4_sampled_all SAMPLED_RESULTS=results/phase4/sampled_all \
#   SAMPLED_COPY_FROM=runs/phase4_sampled bash tools/run_sampled_ruler_unattended.sh --source runs/phase4
# It also waits while the pipeline that writes the source holds the source's .pipeline.lock (that pipeline runs in
# this clone, so the wait for other trainings does not see it; --now skips this wait too: do not use it there).
set -uo pipefail
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "${REPO}"
export PYTHONPATH="${PYTHONPATH:-}"          # sim_env.sh reads it; the setup runs with "set -u"
STUDY="${SAMPLED_STUDY:-phase3}"
ROOT="${SAMPLED_ROOT:-runs/sampled_ruler}"
RES="${SAMPLED_RESULTS:-results/sampled_ruler}"
if [ "${1:-}" != "--here" ]; then
    if [ -n "${SAMPLED_COPY_FROM:-}" ] && [ ! -e "${ROOT}" ]; then
        if [ ! -d "${SAMPLED_COPY_FROM}" ]; then echo "SAMPLED_COPY_FROM=${SAMPLED_COPY_FROM} is not a folder"; exit 2; fi
        cp -a "${SAMPLED_COPY_FROM}" "${ROOT}" && echo "copied ${SAMPLED_COPY_FROM} -> ${ROOT} (what it scored is kept)"
    fi
    mkdir -p "${ROOT}"
    LOG="${ROOT}/pipeline.out"
    INHIBIT=()
    if command -v systemd-inhibit >/dev/null 2>&1 \
            && systemd-inhibit --what=sleep:idle --who="AQI sampled ruler" --why="probe" true >/dev/null 2>&1; then
        INHIBIT=(systemd-inhibit --what=sleep:idle --who="AQI sampled ruler" --why="unattended run" --mode=block)
    fi
    nohup setsid "${INHIBIT[@]}" bash "$0" --here "$@" >> "${LOG}" 2>&1 < /dev/null &
    echo "started in the background (pid $!), $([ ${#INHIBIT[@]} -gt 0 ] && echo 'sleep blocked while it runs' || echo 'no sleep inhibitor available: keep the machine awake')"
    echo "log:     ${REPO}/${LOG}"
    echo "status:  ${REPO}/${ROOT}/STATUS.md"
    exit 0
fi
shift
NOW=0
PILOT=0
PASS=()
SRC=""
prev=""
for a in "$@"; do
    case "${a}" in
        --now) NOW=1 ;;
        --then-pilot) PILOT=1 ;;
        *) PASS+=("${a}") ;;
    esac
    case "${a}" in --source=*) SRC="${a#--source=}" ;; esac
    [ "${prev}" = "--source" ] && SRC="${a}"
    prev="${a}"
done
say() { echo "[sampled] $(date -Is) $*"; }
mkdir -p "${ROOT}" "${RES}"
exec 9> "${ROOT}/.pipeline.lock"
if ! flock -n 9; then say "another copy holds ${ROOT}/.pipeline.lock: not starting a second one"; exit 0; fi

start_pilot() {   # the pilot gets neither this lock (9>&-) nor this folder; its own lock stops a second copy
    if [ "${PILOT}" -ne 1 ]; then return 0; fi
    if grep -q '"state": "finished' runs/utd_pilot/RUN_STATUS.json 2>/dev/null; then
        say "the update-ratio pilot has already finished: not started again"
        return 0
    fi
    say "starting the update-ratio pilot and its watchdog (docs/utd_pilot.md)"
    bash tools/run_utd_pilot_unattended.sh 9>&-
    sleep 5                               # the pipeline takes its lock first, so the watchdog does not start a second
    bash tools/utd_pilot_watchdog.sh 9>&-
}

if [ -f "${ROOT}/DONE" ]; then
    say "this test has already ended ($(cat "${ROOT}/DONE")): nothing to do (delete ${ROOT}/DONE to run it again)"
    start_pilot
    exit 0
fi
say "on $(hostname), commit $(git rev-parse --short HEAD), study ${STUDY}, folder ${ROOT}"
# ---- wait until no other training runs on this machine (its processes name another folder than this clone), and
# until the pipeline that writes the source (in this clone, so not seen there) has let go of its lock
others() {
    pgrep -af "train_aqi_rlpd.py|train_hiril.py|run_campaign.py|synthetic_suite.py|eval_ruler.py" 2>/dev/null \
        | grep -v -F "${REPO}/" | grep -v -e "pgrep" || true
    if [ -n "${SRC}" ] && [ -e "${SRC}/.pipeline.lock" ] && ! flock -n "${SRC}/.pipeline.lock" true 2>/dev/null; then
        echo "the pipeline that writes ${SRC} still runs (it holds ${SRC}/.pipeline.lock)"
    fi
}
if [ "${NOW}" -ne 1 ]; then
    idle=0
    told=0
    while [ "${idle}" -lt 3 ]; do
        busy="$(others)"
        if [ -z "${busy}" ]; then
            idle=$((idle + 1))
        else
            [ "${told}" -eq 1 ] || say "waiting (checked every 5 min): $(echo "${busy}" | head -1 | cut -c1-160)"
            told=1
            idle=0
        fi
        [ "${idle}" -lt 3 ] && sleep 300
    done
    say "nothing else for 15 minutes: starting"
fi
PY="./.venv/bin/python"
if [ ! -x "${PY}" ]; then
    say "no .venv: running tools/setup_workstation.sh"
    bash tools/setup_workstation.sh || say "setup reported a problem; trying to run anyway"
fi
if [ ! -x "${PY}" ]; then say "still no .venv/bin/python: nothing can run"; exit 2; fi
git diff --quiet HEAD -- examples serl_launcher franka_sim || say "WARNING: local changes in the code (git diff HEAD)"

RC=0
for t in tests/test_sampled_ruler.py tests/test_phase3.py; do
    if ! "${PY}" "${t}" >> "${ROOT}/tests.out" 2>&1; then
        say "TEST FAILED: ${t} (see ${ROOT}/tests.out): nothing is scored"
        RC=4
    fi
done
PAR=1
MEM="$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits 2>/dev/null | head -1 | tr -dc '0-9')"
if [ -n "${MEM}" ] && [ "${MEM}" -ge 20000 ]; then PAR=4; fi
if [ "${RC}" -eq 0 ]; then
    say "GPU memory ${MEM:-unknown} MiB: ${PAR} ruler processes side by side unless --parallel is given"
    "${PY}" -u examples/sampled_ruler.py run --study "${STUDY}" --root "${ROOT}" --parallel "${PAR}" \
        ${PASS[@]+"${PASS[@]}"}
    RC=$?
    "${PY}" -u examples/sampled_ruler.py report --study "${STUDY}" --root "${ROOT}" --results "${RES}" \
        || say "WARNING: no report"
fi
say "the test ended with exit ${RC} (0 = complete, 1 = some scorings failed twice, 2 = the source does not fit," \
    "3 = preflight, 4 = tests; see ${ROOT}/STATUS.md)"
# ---- everything needed for the analysis: raw trials, logs, what the campaign recorded, the report (no checkpoints)
cp "${ROOT}/pipeline.out" "${RES}/" 2>/dev/null || true
ARCH="${RES%/}_$(date +%Y%m%d_%H%M).tgz"
if tar czf "${ARCH}" --exclude=.pipeline.lock "${ROOT}" "${RES}" 2>/dev/null; then
    sha256sum "${ARCH}" > "${ARCH}.sha256"
    say "archive ${ARCH} ($(du -h "${ARCH}" | cut -f1)), sha256 in ${ARCH}.sha256"
else
    say "WARNING: could not write ${ARCH}"
fi
echo "exit ${RC}, $(date -Is)" > "${ROOT}/DONE"
start_pilot
exit 0
