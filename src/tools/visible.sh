# vis.sh BLEND TAG : what can be seen from 37 directions, four shares at once
PROJ="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && { pwd -W 2>/dev/null || pwd; })"
S="$PROJ/out/tmp"; T="$PROJ/src/tools"; mkdir -p "$S/af" "$S/pk" "$S/jt" "$S/v/st" "$S/bk"; B=${BLENDER:-/c/Tools/Blender/current/blender}; rm -f "$S"/pk/$2?.json
for k in 0 1 2 3; do $B -b -t 3 "$1" -P "$T/poke.py" -- "$S/pk/$2$k" $k/4 > "$S/pk/$2$k.log" 2>&1 & done; wait; ls "$S"/pk/$2?.json | wc -l
