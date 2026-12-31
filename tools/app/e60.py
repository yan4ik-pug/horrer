# the build for the shops (App Store, Google Play): window.STORE
sub("const APPU='https://yan4ik-pug.github.io/horrer/',SITE=!!window.SITE,ALONE=","const APPU='https://yan4ik-pug.github.io/horrer/',SITE=!!window.SITE,ALONE=!!window.STORE||") if "const APPU='https" in s[:0] else None
# nothing is sold past the shop
sub(" const sp=document.createElement('a');sp.className='donbtn';"," if(window.STORE)return;const sp=document.createElement('a');sp.className='donbtn';")
# the files lie in the program itself: no second copy
sub("op=new Promise(r=>{const t=setTimeout(r,900);try{","op=new Promise(r=>{if(window.STORE)return r();const t=setTimeout(r,900);try{")
