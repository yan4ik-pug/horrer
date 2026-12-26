# the author's program for bans, one file for a computer: python3 tools/ban/make.py keys/priv.json out.html
# The file holds the private keys: it never goes into the repository. Their public halves are BNP in app/src/ban.js.
import sys,os,re,json
D=os.path.dirname(os.path.realpath(__file__));s=open(D+'/program.html',encoding='utf8').read();b=open(D+'/../app/src/ban.js',encoding='utf8').read()
mq=re.search(r'//<<mq\n(.*?)//mq>>',b,re.S).group(1);k=json.load(open(sys.argv[1]))
i=open(D+'/../../index.html',encoding='utf8').read();maps=re.findall(r"\{n:'([^']+)',sky:",i[i.index('const MAPS='):])[:7];gm=re.search(r"const GMN=(\[.*?\])",i).group(1).replace("'",'"')
for a,v in (('/*MQ*/',mq),('/*KEYS*/',json.dumps(k,separators=(',',':'))),('/*MAPS*/',json.dumps(maps,ensure_ascii=False)),('/*GMN*/',gm)):
    assert s.count(a)==1,a;s=s.replace(a,v)
open(sys.argv[2],'w',encoding='utf8').write(s);print(len(s),maps)
