const PSTM={value:3.2};
const PS_RULES=[[/Череп/i,'skull'],[/Павук|Сітк/i,'grid'],[/Небезпек|Радіац|смуг/i,'hazard'],[/Кігт/i,'tiger'],[/Демон/i,'fire'],[/Кристал/i,'ice'],[/Вовк|Гори/i,'camo'],[/Крила/i,'wave'],[/геометрі|орнамент/i,'hex'],[/Шкір/i,'leather'],[/Тактичні|Білі спорт|Білий спорт|спортивн/i,'sport'],
 [/Мопс|Пекінес|Геймер|Вайб|Аркада/i,'meme'],[/Україн/i,'ua'],[/Веселк/i,'rainbow'],
 [/Цифров|Піксел/i,'digital'],[/Камуфл|Лісов|DPM|НАТО|Олива|Піщан|Пустельн|Міськ|Хамелеон|Оперативн|Тактичн|Командир|Снайпер|Бойов|привид|Мисливець/i,'camo'],
 [/Тигр|пантер|Звір/i,'tiger'],[/Дракон|Змі|гадюк/i,'dragon'],
 [/Полум|Вогон|Вогнян|Лава|Магма|Вулкан|Фаєр|Жар/i,'fire'],
 [/Гроза|Шторм|Грім|Заряд|Енерг|Сила|Блискав|Кібератака|Розряд/i,'storm'],
 [/Неон|Кібер|Сіті|Нічне Місто|Нічний патруль|Потік/i,'neon'],
 [/Пальми|Пляж|Маямі|Захід Сонця|Сонячн/i,'sunset'],
 [/Хвил|Морськ|Полярне/i,'wave'],[/Космос|Астро|Галакт|місяць/i,'cosmos'],
 [/Мармур|Діамант|Нефрит|Лотос|Сакура/i,'marble'],[/Крига|Лід|Арктик|Білий Камуфляж/i,'ice'],
 [/Золот|Імператор|Королів|Коронн|Еліта|Потужний|Король/i,'gold'],
 [/Кров|Кривав|Сплеск|Графіт|Графіті|Токсичн|Кислот/i,'splat'],
 [/Карбон/i,'carbon'],[/Соти|сітка/i,'hex'],[/Рубін|Кобальт/i,'case'],[/Дамаск|Сталь|Іржа|Тінь|бетон/i,'steel'],
 [/Градієнт|Термометр|Фіолетовий шторм/i,'fade']];
const PS_PT={camo:'camo',stripes:'tiger',dots:'splat',grid:'grid',grad:'fade',glow:'neon',tiger:'tiger',carbon:'carbon',hex:'hex',marble:'marble',wave:'wave',fade:'fade',dragon:'dragon',ice:'ice',gold:'gold',cosmos:'cosmos',ruby:'case',neon:'neon',beast:'tiger',fire:'fire',poison:'splat',sapphire:'case',dark:'steel',snake:'dragon',desertc:'camo',hunter:'camo',hotcold:'fire',solid:'solid'};
const PS_ST={solid:0,fade:1,camo:2,tiger:3,hex:4,carbon:5,marble:6,steel:7,case:8,neon:9,digital:10,splat:11,storm:12,ua:13,fire:14,wave:15,gold:16,cosmos:17,dragon:18,rainbow:19,grid:20,meme:21,sunset:22,ice:12,leather:23,sport:13,skull:11,hazard:3};
function psStyle(sk){const C=c=>new THREE.Color(c),h=sk.id*9301+49297,rn=i=>((Math.sin(h*(i+1)*12.9898)*43758.5453)%1+1)%1;
 let ty=null;for(const [re,t] of PS_RULES)if(re.test(sk.n)){ty=t;break}if(!ty)ty=PS_PT[sk.pt]||'fade';
 let c1=C(sk.c1||'#444'),c2=C(sk.c2||'#aaa');{const a={},b={};c1.getHSL(a);c2.getHSL(b);if(ty!='steel'&&ty!='solid'){if(a.s>.08)c1.setHSL(a.h,Math.max(a.s,.55),Math.min(.42,Math.max(.12,a.l)));if(b.s>.08)c2.setHSL(b.h,Math.max(b.s,.75),Math.min(.66,Math.max(.42,b.l)))}}const hsl={};c2.getHSL(hsl);let c3=new THREE.Color().setHSL((hsl.h+.08)%1,Math.min(1,hsl.s*1.1),Math.min(.85,hsl.l+.18));
 const P=(a,b,c)=>{c1=C(a);c2=C(b);c3=C(c)};
 if(ty=='fire'&&!/Синій|Зелен/.test(sk.n))P('#1a1210',/Лава|Магма|Вулкан/.test(sk.n)?'#d8360a':'#e8460c','#ffd040');
 if(ty=='gold')P('#c8952a',/Королів|Дракон/.test(sk.n)?'#5a1a10':'#5a3c10','#ffe08a');
 if(ty=='leather')P('#3a2214','#8a5430','#c8a070');if(ty=='sport')P(/Тактичні/.test(sk.n)?'#2a2e26':'#f2f2f2',/Тактичні/.test(sk.n)?'#55604a':'#d0d4da',/Червон/.test(sk.n)?'#d02020':'#1a1a1a');
 if(ty=='hazard'&&/Червон/i.test(sk.n))P('#1a1a1c','#d01818','#ff5040');
 if(ty=='skull')P('#111214','#f2f2f2','#c02020');if(ty=='hazard'&&/Небезпек|Радіац/i.test(sk.n))P('#141414','#ffd21a','#ff8a00');
 if(ty=='ua')P('#1d5fd0','#ffd500','#f0f0f0');
 if(ty=='ice')P('#cfe8ff','#3a7fd8','#ffffff');
 if(ty=='sunset')P('#ff7a3c','#d23a8a','#3a1a5a');
 if(ty=='steel'){const l=c1.getHSL({}).l;if(/Іржа/.test(sk.n))P('#5a3020','#a0582c','#3a3a3a');else{c2=c1.clone().offsetHSL(0,0,.2)}}
 if(ty=='neon'||ty=='storm'||ty=='cosmos'){const hl={};c1.getHSL(hl);if(hl.l>.25)c1=new THREE.Color().setHSL(hl.h,hl.s*.7,.1)}
 if(ty=='splat'&&/Кров|Кривав/.test(sk.n))P('#1a1a1c','#a8101a','#ff3040');
 if(ty=='splat'&&/Токсичн|Кислот/.test(sk.n))P('#151a12','#5cff2a','#d8ff40');
 const S={camo:5,tiger:3,hex:4,carbon:6,digital:6,splat:4,storm:5,neon:5,cosmos:5,dragon:4,grid:4,meme:5,sunset:4,wave:3,gold:4,marble:4,steel:4,case:4,ice:6,fire:4,fade:4,solid:4,ua:4,rainbow:4}[ty]||4;
 if(sk.an){c1=C(sk.c1);c2=C(sk.c2);if(sk.c3)c3=C(sk.c3)}return {st:sk.an?29+sk.an:(PS_ST[ty]??1),c1,c2,c3,S:S*(.85+rn(1)*.3),seed:rn(2)*50,wear:[.3,.22,.14,.08,.05][sk.r||0]*(.6+rn(3)*.8)}}
