#!/bin/bash
# Izrađuje sve figure koje nedostaju, u 4 procesa
PY=${PY:-python}; for i in 0 1 2 3; do $PY figure_izradi.py $i 4 > /tmp/fig$i.log 2>&1 & done; wait; grep -hE "Error|assert" /tmp/fig?.log; true
