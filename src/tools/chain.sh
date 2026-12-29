PROJ="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && { pwd -W 2>/dev/null || pwd; })"
S="$PROJ/out/tmp"; T="$PROJ/src/tools"; mkdir -p "$S/af" "$S/pk" "$S/jt" "$S/v/st" "$S/bk"; cd "$PROJ/src"; B="nice -n 15 ${BLENDER:-/c/Tools/Blender/current/blender}"; N=$1; date +%T
$B -b -P build.py < /dev/null 2>&1 | grep -E "^FAILED|Error|line [0-9]|^parts|no part name"; date +%T
rm -f "$S/fit.lock"; bash "$T/fit_again.sh" fit; tail -2 "$S/fit2.log" | cut -c1-300; date +%T
${PYTHON:-python} -I -X utf8 "$T/overlap_compare.py" > "$S/af${N}c.txt" 2>&1 & $B -b ../out/work.blend -P fasteners.py < /dev/null 2>&1 | grep -E "^FAST|Error"
bash "$T/model_tests.sh" $N; date +%T; echo CHAIN DONE
if grep -q "open 0" "$S/jt$N.txt"; then BL="$S/v/w$N.blend" bash "$T/closeup.sh" d$N "(?!Hood|Roof|Windshield)." "a:1420,150,1330>1070,200,1190:45" "b:1500,-450,1330>1000,-560,1170:35" "c:1560,330,1380>1000,300,1150:28" "d:1900,0,1500>1050,0,1080:24" > /dev/null 2>&1; fi; echo PICTURES DONE
