# lauf.sh "<name B H Proben>" … : bis zu drei Szenen gleichzeitig
cd /tmp/claude-0/s/192687091805/scratchpad/welt
printf '%s\n' "$@" | xargs -P ${J:-3} -I{} sh -c 'set -- {}; timeout 560 ../bl/bin/python -W ignore szene.py $1 $2 $3 $4 > l_$1_$2.txt 2>&1 </dev/null; grep -E "Error|line [0-9]+, in|^fertig" l_$1_$2.txt | tail -3'
