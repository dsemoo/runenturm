# all.sh ids...  backt drei Figuren gleichzeitig und packt sie
cd /tmp/claude-0/s/192687091805/scratchpad/sculpt; printf '%s\n' "$@" | OMP_NUM_THREADS=2 xargs -P 3 -I{} sh -c '../bl/bin/python sculpt.py {} ${RES:-1024} > log_{} 2>&1 || { echo FEHLER {}; exit 1; }' && python3 -I pack.py "$@" | cut -c1-110
