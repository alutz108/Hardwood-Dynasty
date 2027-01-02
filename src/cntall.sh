# cntall.sh FILE MIN SHOW seeds... : several games, two at a time
F=$1;M=$2;SH=$3;shift 3;O=/tmp/claude-0/s/262365429612/scratchpad/cnt;mkdir -p $O
T=(Maryland Duke Dayton Towson Kansas Vermont Gonzaga Delaware Houston Drake Purdue Temple)
printf "%s\n" "$@" | xargs -P 2 -I{} bash -c 'T=(Maryland Duke Dayton Towson Kansas Vermont Gonzaga Delaware Houston Drake Purdue Temple);timeout 1100 python3 cnt.py '$F' ${T[$(( {} % 12 ))]} $(( {} % 8 )) {} auto,auto '$M' '$SH' > '$O'/c_'$M'_{}.txt 2>&1'
grep -h "^WH\|^FIN\|STILL\|PAGEERR" $O/c_${M}_*.txt | cut -c1-900
