sub("//<<acc.js\n","");i=s.index("// ---- account: nick, number and picture");j=s.index("//acc.js>>\n")+len("//acc.js>>\n");s=s[:i]+s[j:]
sub("// daily reward\nconst DAILY=","//<<acc.js\n//acc.js>>\n\n// daily reward\nconst DAILY=")
sub("el.querySelector('.xpbar div').style.width=(nx?(xp-RANKS[r][1])/(nx[1]-RANKS[r][1])*100:100)+'%'}","el.querySelector('.xpbar div').style.width=(nx?(xp-RANKS[r][1])/(nx[1]-RANKS[r][1])*100:100)+'%';accUI()}")
