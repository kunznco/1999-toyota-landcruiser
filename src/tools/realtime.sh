#!/bin/bash
# Build the interactive model and check articulation without making stills.
# Run with Git Bash. A label gives this run its own test logs.
set -eu -o pipefail
cd "$(dirname "$0")/.."
B="${BLENDER:-/c/Tools/Blender/current/blender}"
S="$(cd .. && { pwd -W 2>/dev/null || pwd; })/out/tmp"
T="$({ pwd -W 2>/dev/null || pwd; })/tools"
id="${1:-1}"
mode="${2:-build}"
[[ "$id" =~ ^[a-zA-Z0-9_-]+$ ]] || exit 2
mkdir -p "$S/rt-$id" "$S/jt" "$S/af" "$S/v"
D="$S/rt-$id"
function blender_step {
    local label=$1
    shift
    echo "$(date +%T) $label"
    if ! nice -n 15 "$B" -b -t 5 --python-exit-code 1 "$@" < /dev/null > "$D/$label.log" 2>&1; then
        tail -35 "$D/$label.log"
        exit 1
    fi
}
if [ "$mode" = build ]; then
    # The connector check reads the owner's licensed copy of the manual index. It is not in the repository.
    if [ -d ../manuals/EM0010U ]; then ${PYTHON:-python} -I -X utf8 "$T/make_connectors.py" --check
    else echo "No manuals/EM0010U folder: skipped the connector check"; fi
    blender_step wires --factory-startup -P "$T/sync_wires.py" -- check
    blender_step build --factory-startup -P build.py
    tail -8 "$D/build.log"
    grep -q '^FAILED SECTIONS: none' "$D/build.log"
    grep -q '^no part name: none | no data: none' "$D/build.log"
fi
if [ "$mode" = build ] || [ "$mode" = fit ]; then
    echo "$(date +%T) Fitting"
    # Bound the commit of each Windows Boolean worker. The option
    # applies only to this invocation of the batch fit.
    LC_FIT_LIMIT_MB="${LC_FIT_LIMIT_MB:-5120}" nice -n 15 bash make.sh fit 2>&1 | tee "$D/fit.log"
    grep -q 'FIT FAILED' "$D/fit.log" && exit 1
    test "$(grep -c 'CLASH' "$D/fit.log")" -eq 3
    blender_step fasteners ../out/work.blend -P fasteners.py
    tail -5 "$D/fasteners.log"
elif [ "$mode" != test ] && [ "$mode" != export ]; then
    echo "Expected build, fit, test, or export"
    exit 2
fi
if [ "$mode" != export ]; then
    # The overlap list model/clashes.csv holds the owner's review of each overlap. It is not in the repository.
    if [ -f ../model/clashes.csv ]; then ${PYTHON:-python} -I -X utf8 "$T/overlap_compare.py" > "$D/overlaps.txt"
    else echo "No model/clashes.csv: skipped the overlap comparison" | tee "$D/overlaps.txt"; fi
    blender_step view ../out/work.blend -P finish.py -- view
    grep '^viewer glb' "$D/view.log"
    ${PYTHON:-python} -I -X utf8 -c "from pathlib import Path; assert all(0<p.stat().st_size<32*1024**2 for p in map(Path,['../viewer/parts.glb','../viewer/parts2.glb'])), 'check viewer asset sizes'"
    ${PYTHON:-python} -I -X utf8 page/assemble.py test
    blender_step materials ../out/work.blend -P "$T/no_material.py"
    echo "$(date +%T) Articulation tests"
    bash "$T/joint_tests.sh" "$(cd .. && { pwd -W 2>/dev/null || pwd; })/out/work.blend" > "$D/joints.txt" 2>&1
    grep -q 'open 0' "$D/joints.txt" || { head -12 "$D/joints.txt"; exit 1; }
    if grep -qE 'Error|open [1-9]' "$D/joints.txt"; then
        tail -25 "$D/joints.txt"
        exit 1
    fi
fi
if [ "$mode" = export ]; then
    blender_step blend ../out/work.blend -P finish.py -- blend
    tail -7 "$D/blend.log"
    blender_step glb ../out/work.blend -P finish.py -- glb
    tail -6 "$D/glb.log"
    if [ -f ../model/clashes.csv ]; then (cd .. && ${PYTHON:-python} -I -X utf8 "$T/overlap_csv.py") > "$D/clashes.log"; fi
    ${PYTHON:-python} -I -X utf8 page/assemble.py test
fi
echo "$(date +%T) Done. Logs in $D"
