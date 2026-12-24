# usage, from anywhere: bash plan/tov-review/tools/place.sh <absolute batch dir> <letter/name> …  (do not pipe to head)
cd ~/splectrum/the-world-of-splectrum; B=$1; shift
for x in "$@"; do python3 plan/tov-review/tools/rework.py $x $B/drafts/${x#*/}.txt 2>&1|tail -1; done
python3 plan/tov-review/tools/letters.py "$@" >/dev/null; python3 plan/tov-review/tools/check.py "$@"
