cd /home/claude/wik/w
B=https://dumps.wikimedia.org/jawiki/latest
one(){ curl -sS --retry 5 "$B/$1" | bzcat | ../flt ../want.txt > "$2.txt"; echo "$1 ${PIPESTATUS[*]}" >> log; }
rm -f log
(one jawiki-latest-pages-articles1.xml-p1p114794.bz2 1; one jawiki-latest-pages-articles3.xml-p390429p902407.bz2 3; one jawiki-latest-pages-articles5.xml-p1721647p2807947.bz2 5; one jawiki-latest-pages-articles2.xml-p114795p390428.bz2 2) &
(one jawiki-latest-pages-articles6.xml-p2807948p4307947.bz2 6; one jawiki-latest-pages-articles6.xml-p4307948p5327777.bz2 7; one jawiki-latest-pages-articles4.xml-p902408p1721646.bz2 4) &
wait; echo done >> log
