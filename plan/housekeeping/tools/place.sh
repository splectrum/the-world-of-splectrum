# usage, from anywhere: bash plan/housekeeping/tools/place.sh <absolute batch dir> <letter/name> …  (do not pipe to head)
cd ~/splectrum/the-world-of-splectrum; B=$1; shift
for x in "$@"; do python3 plan/housekeeping/tools/rework.py $x $B/drafts/${x#*/}.txt 2>&1|tail -1; done
python3 plan/housekeeping/tools/letters.py "$@" >/dev/null; python3 plan/housekeeping/tools/check.py "$@"
