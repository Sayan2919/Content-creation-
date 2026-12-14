# Scenes for the "Types of AI agents and the agent loop" Reel. Each element: (html, narration or None).
def node(x,y,w,h,lbl,col,title,sub):
    return bx(x,y,w,h,lbl,col,title,sub,border=col)
def card(lbl,col,title,body,ex):
    return (f'<div class="e card" style="border-color:{col};margin-bottom:22px;padding:26px 34px"><div class="lbl" style="color:{col}">{lbl}</div>'
            f'<div class="p" style="color:#fff;font-weight:700;font-size:44px">{title}</div><div class="p" style="font-size:36px">{body}</div>'
            f'<div class="p" style="font-size:32px;color:#8B93A7;margin-top:8px">e.g. {ex}</div></div>')
def step(k,cls,txt): return f'<div class="e tl"><div class="k {cls}">{k}</div><div class="v">{txt}</div></div>'
S=[
 ('',[('<div class="e tag">AI agents · explained calmly</div>',None),
  ('<div class="e h" style="font-size:116px">The <span class="a">agent loop</span>,<br>and 5 types of agents</div>','What actually makes an AI agent an agent? And what types of agents are there?'),
  ('<div class="e p" style="margin-top:56px">A chatbot answers once.<br><b style="color:#fff">An agent keeps going until the job is done.</b></div>','A chatbot answers once. An agent keeps going, until the job is done. The secret is a loop.')]),
 ('top:230px;bottom:380px',[('<div class="e tag" style="margin-bottom:24px">01 · The agent loop</div>',None),
  ('<div class="dg" style="height:1100px">',None),
  ('<div class="e card" style="position:absolute;left:0;top:0;width:870px;box-sizing:border-box;border-color:#FFB547;padding:22px 32px"><div class="lbl o">GOAL</div><div class="p" style="color:#fff;margin:0">"Book the cheapest flight to Goa on Friday"</div></div>','It starts with a goal. Book the cheapest flight to Goa on Friday.'),
  (node(235,290,400,190,'1 · THINK','#9B87FF','Reason','What should I do next?'),'Step one. Think. The LLM reasons about the goal and decides the next step.'),
  (arrow(640,430,700,550,col='#9B87FF'),None),
  (node(470,560,400,190,'2 · ACT','#5CC8FF','Use a tool','search, code, API call'),'Step two. Act. It calls a tool. A search, some code, or an API.'),
  (arrow(700,755,645,860,col='#5CC8FF'),None),
  (node(235,830,400,190,'3 · OBSERVE','#3DDC97','Read the result','What happened?'),'Step three. Observe. It reads what the tool returned.'),
  (arrow(230,900,170,760,col='#3DDC97'),None),
  (node(0,560,400,190,'4 · CHECK','#E25C8A','Done yet?','No → loop again'),'Step four. Check. Is the goal done? If not, it goes back to thinking, with new information.'),
  (arrow(170,555,228,430,col='#E25C8A'),None),
  ('<div class="e p" style="position:absolute;left:0;top:1050px;width:870px;text-align:center;color:#fff;font-size:38px">Yes → give the final answer ✓</div>','If yes, it stops, and gives you the final answer.'),
  ('</div>',None)]),
 ('',[('<div class="e tag">02 · The loop in action</div>',None),
  (step('THINK','kt','I need flight prices for Friday'),'Here it is in action. Think: I need flight prices for Friday.'),
  (step('ACT','ka','search_flights("Goa", "Friday")'),'Act: it calls the flight search tool.'),
  (step('SEE','ko','3 flights: $89, $112, $140'),'Observe: three flights come back.'),
  (step('THINK','kt','$89 is cheapest. Book it.'),'Think again: eighty nine dollars is the cheapest. Book it.'),
  (step('ACT','ka','book_flight(id=1)'),'Act: it calls the booking tool.'),
  (step('SEE','ko','Booking confirmed ✓'),'Observe: booking confirmed.'),
  ('<div class="e card" style="margin-top:24px;border-color:#1FA971"><div class="lbl g">DONE → ANSWER</div><div class="p" style="color:#fff">"Booked! Friday, 7:40 am, $89."</div></div>','Goal reached. So it answers. Two laps of the loop, and the job is done. This pattern is often called ReAct: reason, then act.')]),
 ('',[('<div class="e tag">03 · 5 types of agents</div>',None),
  ('<div class="e p" style="margin-bottom:30px">From simplest to smartest:</div>','Now, the types of agents. There are five classic types, from simplest to smartest.'),
  (card('TYPE 1','#8B93A7','Simple reflex','If this, then that. No memory.','a thermostat'),'One. Simple reflex agents. If this, then that. They only react to what they see right now. Like a thermostat.'),
  (card('TYPE 2','#9B87FF','Model-based reflex','Keeps memory of the world.','a robot vacuum mapping rooms'),'Two. Model based reflex agents. They keep a memory of the world, like a robot vacuum that remembers which rooms are clean.'),
  (card('TYPE 3','#5CC8FF','Goal-based','Plans steps to reach a goal.','maps finding a route'),'Three. Goal based agents. They plan a sequence of steps to reach a goal. Like maps, finding a route.')]),
 ('',[('<div class="e tag">03 · 5 types of agents</div>',None),
  (card('TYPE 4','#FFB547','Utility-based','Picks the best option by a score.','cheapest + fastest flight'),'Four. Utility based agents. Not just any way to the goal, but the best one, by a score. Cheapest, fastest, or safest.'),
  (card('TYPE 5','#3DDC97','Learning','Gets better from feedback.','recommendations that improve'),'Five. Learning agents. They improve from feedback over time, like recommendations that get better the more you use them.'),
  ('<div class="e card" style="margin-top:10px;border-color:#7C5CFF;background:#1B1640"><div class="lbl a">TODAY\'S LLM AGENTS</div><div class="p" style="color:#fff">Mix them all: memory + goals + scoring + feedback, with an LLM as the brain</div></div>','Today\'s LLM agents mix all of these. Memory, goals, choosing the best option, and learning from feedback. With an LLM as the brain, running the loop.')]),
 ('',[('<div class="e tag">Recap</div>',None),
  (step('LOOP','kt','Think → Act → Observe → Check'),'So, to recap. Every agent runs a loop: think, act, observe, check.'),
  (step('REPEAT','ka','Until the goal is done'),'It repeats until the goal is done.'),
  (step('TYPES','ko','Reflex · Model · Goal · Utility · Learning'),'And there are five classic types: reflex, model based, goal based, utility based, and learning.'),
  (step('NOW','kd','LLM agents combine them all'),'Modern AI agents combine them all.')]),
 ('',[('<div class="e tag">Save this</div>',None),
  ('<div class="e h" style="font-size:112px">One AI concept a day.</div>','One AI concept a day.'),
  ('<div class="e h a" style="font-size:112px">Explained calmly.</div>','Explained calmly.'),
  (f'<div class="e p" style="margin-top:56px">Follow <b style="color:#fff">{H}</b></div>','Follow the A.I. whisper.')]),
]
