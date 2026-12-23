cd /home/claude/sensei; D=${2:-/home/claude/kokugo-app}; python3 -m http.server 8766 -d $D >/dev/null 2>&1 & P=$!
sleep 1; cd /home/claude/sensei; python3 run.py big.json big_$1.json 8766; kill $P
