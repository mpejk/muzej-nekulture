#!/bin/bash
# Peče zadane sobe redom: sve.sh U K R1 ...
cd "$(dirname "$0")"; PY=${PY:-python}
for k in "$@"; do timeout 1200 nice -n 8 $PY ispeci.py $k 1 > /tmp/b$k.log 2>&1; grep -E "^$k:|Error|line [0-9]" /tmp/b$k.log; done; echo GOTOVO
