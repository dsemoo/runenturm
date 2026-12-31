# batch.sh <Auflösung> ids...  exportiert, backt und packt im Hintergrund
D=/tmp/claude-0/s/192687091805/scratchpad/sculpt; R=$1; shift; bash $D/ex.sh "$@" && RES=$R bash $D/all.sh "$@"; echo FERTIG
