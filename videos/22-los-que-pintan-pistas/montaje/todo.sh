cd /home/claude/w/q
for v in 1 2; do for s in "8 0:81" "1 0:45" "2 0:45" "3 0:72" "4 0:27" "5 0:45" "6 0:42" "7 0:60"; do set -- $s; /home/claude/venv/bin/python mundo.py $1 .6667 6 fr $2 2>&1 | grep --line-buffered -E '^T|Error'; done; done; echo FIN
