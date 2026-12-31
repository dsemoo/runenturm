# alles.sh modell id : backen, packen, nah und fern ansehen
D=/tmp/claude-0/s/192687091805/scratchpad; cd $D/form; timeout 400 $D/bl/bin/python -W ignore backen.py $1 $2 1024 ${3:-22000} 2>&1 | grep -E "Error|line|verdeckt|FERTIG"; cd $D/sculpt; python3 -I pack.py $2 | cut -c1-60; cd $D/form; bash spiel.sh $2 '{"w":3,"W":700,"H":700,"fps":10,"d":3.6,"y":0.95,"at":[0.3,0.7,2.2,3.4,3.7,4.0]}'
