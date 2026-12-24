import sys,re,json
for l in sys.stdin:
    m=re.match(r'(\S+) (\S*) ?map (\d) mode (\d) (\d+)s real (\S+) min (\{.*\}) (\[.*\])',l)
    if not m: print(l[:200]);continue
    d=json.loads(m[7]);print('acc',m[2],'map',m[3],'mode',m[4],m[6],'min', {k:d[k] for k in ['alliesDead','enemiesDead','W','rounds','avg','plants','stuckPct','inwallPct','errs','iw','sp','hit50','hitMax'] if k in d}, m[8])
