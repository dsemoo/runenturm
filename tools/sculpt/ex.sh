# ex.sh ids...  exportiert Figuren mit feineren Grundformen
cd /home/user/runenturm; D=/tmp/claude-0/s/192687091805/scratchpad/sculpt; cp $D/_ex.js src/_ex.js; npx esbuild src/_ex.js --bundle --platform=node --outfile=$D/ex.cjs --log-level=error; rm src/_ex.js; OUT=$D node $D/ex.cjs "$@" 2>&1 | grep Teile
