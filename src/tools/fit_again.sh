# wait for the running fit, then fit again; the end is marked by DONE in fit2.log
PROJ="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && { pwd -W 2>/dev/null || pwd; })"
S="$PROJ/out/tmp"; T="$PROJ/src/tools"; mkdir -p "$S/af" "$S/pk" "$S/jt" "$S/v/st" "$S/bk"; cd "$PROJ/src"
while [ -f "$S/fit.lock" ]; do sleep 2; done; touch "$S/fit.lock"; nice -n 15 bash make.sh $1 > "$S/fit2.log" 2>&1; echo DONE >> "$S/fit2.log"; rm -f "$S/fit.lock"
