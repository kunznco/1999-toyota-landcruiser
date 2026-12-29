#!/bin/bash
# make.sh : whole model from source. build -> fit test -> two fit rounds (parts cut to fit each other) -> fit test. About 4 minutes.
# results: out/raw.blend (as built), out/work.blend (fitted), out/clash_raw.json, out/clash_fit.json. Then run finish.py and render.py.
cd "$(dirname "$0")"; B=${BLENDER:-/c/Tools/Blender/current/blender}; O=$(cd ..; { pwd -W 2>/dev/null || pwd; })/out; mkdir -p "$O"/fit; set -o pipefail
[ "$1" = fit ] || { $B -b -P build.py 2>&1 | grep -E "^parts|FAILED|no part"; }      # "make.sh fit" skips the build
$B -b "$O"/raw.blend -P clash.py -- "$O"/clash_raw.json 2>&1 | grep CLASH
round() { rm -f "$O"/fit/$1?.blend "$O"/fit/$1?.json; for k in 0 1 2 3 4 5 6 7; do $B -b -t 2 "$O"/$1.blend -P lc_fit.py -- "$2" $k 8 "$O"/fit/$1$k > "$O"/fit/$1$k.log 2>&1 & done; wait
  if grep -hE "Error|error:" "$O"/fit/$1?.log || [ $(ls "$O"/fit/$1?.blend | wc -l) != 8 ]; then echo FIT FAILED; exit 1; fi; $B -b "$O"/$1.blend -P lc_fit.py -- join "$O"/fit/$1{0,1,2,3,4,5,6,7} 2>&1 | grep -E "Error"; cp "$O"/joints.json "$O"/fit/$1_joints.json
  $B -b "$O"/work.blend -P clash.py -- "$3" 2>&1 | grep CLASH; }
round raw "$O"/clash_raw.json "$O"/clash_1.json; round work "$O"/clash_1.json "$O"/clash_fit.json
