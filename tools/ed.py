# small exact edits of the page: python3 ed.py file_with_edits.py
import sys
F='/home/user/horrer/index.html';s=open(F,encoding='utf8').read()
def sub(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:100],c);s=s.replace(a,b)
def cut(a,b,new=''):
    global s
    assert s.count(a)==1,(a[:80],s.count(a));i=s.index(a);j=s.index(b,i+len(a));s=s[:i]+new+s[j:]
exec(open(sys.argv[1]).read());open(F,'w',encoding='utf8').write(s);print('ok',len(s))
