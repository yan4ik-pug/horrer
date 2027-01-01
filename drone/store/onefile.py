# the whole game in one html file: python3 store/onefile.py out.html
import re,sys,base64,os
R=os.path.dirname(os.path.abspath(__file__))+'/../';rd=lambda f:open(R+f,encoding='utf8').read()
s=rd('index.html')
s=re.sub(r'url\((fonts/[^)]+)\)',lambda m:'url(data:font/woff2;base64,'+base64.b64encode(open(R+m[1],'rb').read()).decode()+')',s)
s=re.sub(r'<script src="([^"]+)"></script>',lambda m:'<script>\n'+rd(m[1]).replace('</script','<\\/script')+'</script>',s)
s=re.sub(r"'((?:img|snd)/[^']+)'",lambda m:"'data:"+{'webp':'image/webp','jpg':'image/jpeg','mp3':'audio/mpeg'}[m[1].split('.')[-1]]+';base64,'+base64.b64encode(open(R+m[1],'rb').read()).decode()+"'",s)
assert 'src="' not in s.split('<script>')[0];open(sys.argv[1],'w',encoding='utf8').write(s)
