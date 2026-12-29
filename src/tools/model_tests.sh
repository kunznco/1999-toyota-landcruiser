# independent tests on the fitted model, two groups side by side, low priority. Results in $S/af/
PROJ="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && { pwd -W 2>/dev/null || pwd; })"
S="$PROJ/out/tmp"; T="$PROJ/src/tools"; mkdir -p "$S/af" "$S/pk" "$S/jt" "$S/v/st" "$S/bk"; cd "$PROJ/src"; B="nice -n 15 ${BLENDER:-/c/Tools/Blender/current/blender}"; W="$S/v/w$1.blend"; mkdir -p "$S/af"; rm -f "$S"/af/*; cp ../out/work.blend "$W"
( bash "$T/joint_tests.sh" "$W" > "$S/jt$1.txt" 2>&1; echo ok > "$S/af/joints" ) &
( $B -b -t 2 "$W" -P finish.py -- view > "$S/af/view.log" 2>&1; $B -b -t 2 "$W" -P "$T/no_material.py" > "$S/af/nm.log" 2>&1; bash "$T/visible.sh" "$W" a$1 > "$S/af/vis.log" 2>&1; cp "$T"/visible_base/*.json "$S/pk/"; ${PYTHON:-python} -I "$T/visible_compare.py" "$S" base a$1 > "$S/af/viscmp.txt" 2>&1; echo ok > "$S/af/view" ) &
wait; echo DONE > "$S/af/done"
