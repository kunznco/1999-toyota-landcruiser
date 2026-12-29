#!/bin/bash
# go.sh PREFIX VIEWS_A VIEWS_B : build, measure, render two view sets side by side
cd "$(dirname "$0")"; B=${BLENDER:-/c/Tools/Blender/current/blender}; $B -b --factory-startup -P build.py > ../out/build.log 2>&1; grep -vE "^Blender|^$|Info" ../out/build.log
$B -b ../out/work.blend -P check_size.py > ../out/size.log 2>&1 &
$B -b ../out/work.blend -P shot.py -- ../out/prev/$1_ $2 1200 740 24 > ../out/s1.log 2>&1 &
[ -n "$3" ] && $B -b ../out/work.blend -P shot.py -- ../out/prev/$1_ $3 1200 740 24 > ../out/s2.log 2>&1 &
$B -b ../out/ext.blend -P ids.py -- ../out/prev > ../out/ids.log 2>&1 &
wait; ${PYTHON:-python} -I overlay.py ../out/prev ../ref; ${PYTHON:-python} -I prof.py ../out/prev ../ref; grep -vE "OGC|Read blend|^Blender|^$" ../out/size.log; grep -hiE "error" ../out/s1.log ../out/s2.log; true
