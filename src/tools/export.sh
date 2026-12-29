PROJ="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && { pwd -W 2>/dev/null || pwd; })"
S="$PROJ/out/tmp"; T="$PROJ/src/tools"; mkdir -p "$S/af" "$S/pk" "$S/jt" "$S/v/st" "$S/bk"; cd "$PROJ/src"; B="nice -n 15 ${BLENDER:-/c/Tools/Blender/current/blender}"; W="$PROJ/out/work.blend"; rm -f "$S/v/st/"*.png "$S/v/st/done.txt"; mkdir -p "$S/v/st"
( $B -b -t 3 "$W" -P finish.py -- blend > "$S/af/blend.log" 2>&1; $B -b -t 3 "$W" -P finish.py -- glb > "$S/af/glb.log" 2>&1; cd .. && ${PYTHON:-python} -I -X utf8 "$T/overlap_csv.py" > "$S/af/clcsv.log" 2>&1 ) &
bash "$T/stills.sh" "$W" & wait; echo EXPORTED
