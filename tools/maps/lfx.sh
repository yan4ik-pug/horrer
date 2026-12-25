# bash lfx.sh map5 "kinds" [write]
python3 libfix.py $1 "$2" old && python3 libfix.py $1 "$2" $3
