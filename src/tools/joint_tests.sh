PROJ="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && { pwd -W 2>/dev/null || pwd; })"
S="$PROJ/out/tmp"; T="$PROJ/src/tools"; mkdir -p "$S/af" "$S/pk" "$S/jt" "$S/v/st" "$S/bk"; B=${BLENDER:-/c/Tools/Blender/current/blender}; W=${1:-$PROJ/out/raw.blend}; mkdir -p "$S/jt"
for m in joints list lo half up hi left right leftlo rightlo lefthi righthi; do nice -n 15 $B -b -t 2 "$W" -P "$T/joints.py" -- $m > "$S/jt/$m.txt" 2>&1 & sleep .1; while [ $(jobs -r | wc -l) -ge 7 ]; do sleep .2; done; done; wait
for m in joints list lo half up hi left right leftlo rightlo lefthi righthi; do echo "== $m"; grep -vE "Blender|OGC3D|blend  |^$" "$S/jt/$m.txt"; done
