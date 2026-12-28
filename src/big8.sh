# bash big8.sh FILE TAG MINS : eight games, two at a time
cd /home/claude/fo; rm -f /tmp/b8_$2.done cl_$2_*
( ( timeout 1500 python3 calm.py $1 "Maryland|Houston|Florida|Marquette" $2 $3 71 & timeout 1500 python3 calm.py $1 "Purdue|Kansas|Oregon|VCU" $2 $3 72 & wait ); touch /tmp/b8_$2.done ) >/tmp/b8_$2.log 2>&1 </dev/null &
