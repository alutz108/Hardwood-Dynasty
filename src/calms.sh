# bash calms.sh FILE TAG MINS : four games, two at a time, in the background
cd /home/claude/fo; rm -f /tmp/calm_$2.done
( timeout 1500 python3 calm.py $1 "Maryland|Kansas" $2 $3 41 & timeout 1500 python3 calm.py $1 "Purdue|Drake" $2 $3 42 & wait; touch /tmp/calm_$2.done ) >/tmp/calm_$2.log 2>&1 </dev/null &
