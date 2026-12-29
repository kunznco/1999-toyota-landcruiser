# v.sh out "keep-regex" "name:cam>target:lens" ...   close views of only the parts that match
PROJ="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && { pwd -W 2>/dev/null || pwd; })"
cd "$PROJ/src"; S="$PROJ/out/tmp"; T="$PROJ/src/tools"; mkdir -p "$S/af" "$S/pk" "$S/jt" "$S/v/st" "$S/bk"; O=$1; K=$2; W=${BL:-../out/raw.blend}; shift 2; rm -f "$S/bk/$O"_*.png
for v in "$@"; do nice -n 15 ${BLENDER:-/c/Tools/Blender/current/blender} -b -t 3 "$W" -P "$T/closeup.py" -- "$S/bk/$O" "$K" "$v" > "$S/bk/v_${v%%:*}.log" 2>&1 & done; wait; grep -hE "Error" "$S"/bk/v_*.log | head -3; ${PYTHON:-python} -I "$T/sheet.py" "$S/bk/$O.png" "$S/bk/$O"_*.png
