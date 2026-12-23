cd /home/claude/sensei; python3 -m http.server 8765 -d /home/claude/kokugo-app >/dev/null 2>&1 & P=$!
sleep 1; cd /home/claude/sensei; for g in gold jm jr; do [ $g = jr ] && [ "$2" != jr ] && continue; python3 run.py $g.json ${g}_$1.json 8765; done; python3 cmp.py gold.json gold_$1.json; python3 jc.py jm.json jm_$1.json jb_$1.json; [ "$2" = jr ] && python3 jc.py jr.json jr_$1.json jrb_$1.json
(cd /home/claude/kokugo-app/tools/furi; python3 txt.py cases{1,2,3,4,5,6,7,8,9}.txt | grep "全体\|×\|ERR"); kill $P
