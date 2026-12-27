# fewer big words in the middle of the screen: the bar at the top, the list of kills and the card of the killer say it already
sub("if(bots.some(b=>b.alive&&b.team==0))say('Тебе вбито. Твої союзники продовжують бій',2200)}","}")
sub("if(attT==0)say(who.isP?'Ти підібрав заряд':who.name+' підібрав заряд',1400)}","if(who.isP)say('Ти підібрав заряд',1400)}")
sub("say(who.name+' заклав заряд на '+st.n+'! Захищай точку',2400)}","}")
sub("say('Заряд на точці '+st.n+'! Стань поруч і '+(touch?'тримай РОЗМ':'натисни E'),2800)}","}")
sub("say('Заряд закладено! Захищай точку '+st.n,2000)}}","}}")
sub(":'Не дай знешкодити заряд',",":'Заряд на точці '+bomb.st.n+': не дай знешкодити',")
sub("say('Заряд впав! Підбери його',1800)","0")
