# Scenes for the "What is MCP?" Reel. Each element: (html, narration or None).
APPS=[('AI APP','Chat app'),('AI APP','Code editor'),('AI APP','Your agent')]
TOOLS=['GitHub','Calendar','Database','Slack']
AY=[90,375,660]; TY=[0,240,480,720]
def lines(pairs,col):
    s='<svg class="e" width="870" height="900">'
    for x1,y1,x2,y2 in pairs: s+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="4" opacity=".85"/>'
    return s+'</svg>'
def apps(): return [(bx(0,y,250,150,l,'#9B87FF',t,border='#7C5CFF'),None) for (l,t),y in zip(APPS,AY)]
def tools(): return [(bx(620,y,250,140,'TOOL','#3DDC97',t,border='#1FA971'),None) for t,y in zip(TOOLS,TY)]
MESS=lines([(250,a+75,620,t+70) for a in AY for t in TY],'#E25C8A')
HUB='<div class="e" style="position:absolute;left:345px;top:360px;width:180px;height:180px;border-radius:50%;background:radial-gradient(circle,#7C5CFF,#4B33C9);display:flex;align-items:center;justify-content:center;font-family:Inter Display;font-weight:800;font-size:56px;color:#fff;box-shadow:0 0 80px rgba(124,92,255,.6)">MCP</div>'
CLEAN=lines([(250,a+75,350,450) for a in AY]+[(520,450,620,t+70) for t in TY],'#9B87FF')
S=[
 ('',[('<div class="e tag">AI concepts · explained calmly</div>',None),
  ('<div class="e h" style="font-size:150px">What is <span class="a">MCP?</span></div>','What is M C P?'),
  ('<div class="e p" style="margin-top:56px">Think of it as the<br><b style="color:#fff">USB-C port for AI.</b></div>','The easiest way to think of it: it\'s like a U S B C port, for AI.')]),
 ('',[('<div class="e tag">01 · The problem</div>',None),
  ('<div class="e h2">AI needs to connect to <span class="o">your tools.</span></div>','An AI is much more useful when it can use your tools.'),
  ('<div class="e card"><div class="p">Read your files · Check your calendar · Open GitHub issues · Query a database</div></div>','Reading your files, checking your calendar, or looking things up in a database.'),
  ('<div class="e card" style="border-color:#FFB547"><div class="lbl o">BUT</div><div class="p">Every app needed a <b style="color:#fff">custom connection</b> to every tool.</div></div>','But before, every AI app needed its own custom connection, to every single tool.')]),
 ('top:250px;bottom:400px',[('<div class="e tag" style="margin-bottom:24px">Without a standard · 3 apps × 4 tools</div>',None),
  ('<div class="dg">',None)]+apps()+tools()+[
  (MESS,'Three apps and four tools means twelve separate connections to build and maintain.'),
  ('<div class="e" style="position:absolute;left:300px;top:880px;font-family:JetBrains Mono;font-size:40px;color:#E25C8A">= 12 connections</div>','It gets messy, fast.'),
  ('</div>',None)]),
 ('top:250px;bottom:400px',[('<div class="e tag" style="margin-bottom:24px">With MCP · one shared standard</div>',None),
  ('<div class="dg">',None)]+apps()+tools()+[
  (HUB,'M C P, the Model Context Protocol, fixes this with one shared standard.'),
  (CLEAN,'Each tool connects to M C P once. Each app speaks M C P once. And now, any app works with any tool.'),
  ('<div class="e" style="position:absolute;left:330px;top:880px;font-family:JetBrains Mono;font-size:40px;color:#3DDC97">= 7 connections</div>','Seven connections, instead of twelve. And it keeps scaling.'),
  ('</div>',None)]),
 ('',[('<div class="e tag">02 · How it\'s built</div>',None),
  ('<div class="e h2" style="font-size:88px">Clients &amp; <span class="g">servers</span></div>','It has two sides.'),
  ('<div class="e tl"><div class="k kt">CLIENT</div><div class="v">Lives inside the AI app</div></div>','An M C P client lives inside the AI app.'),
  ('<div class="e tl"><div class="k ka">SERVER</div><div class="v">Wraps one tool or data source</div></div>','An M C P server wraps one tool or data source, like GitHub or your calendar.'),
  ('<div class="e card" style="margin-top:24px"><div class="lbl" style="color:#8B93A7">A SERVER CAN OFFER</div><div class="p"><b style="color:#B5A6FF">Tools</b>: actions it can take<br><b style="color:#3DDC97">Resources</b>: data it can read<br><b style="color:#FFB547">Prompts</b>: ready-made templates</div></div>','A server can offer tools, which are actions. Resources, which is data to read. And prompts, which are ready made templates.')]),
 ('',[('<div class="e tag">03 · In action</div>',None),
  ('<div class="e card"><div class="lbl o">YOU ASK</div><div class="p">"What\'s on my calendar tomorrow? Email the team a summary."</div></div>','Say you ask: what\'s on my calendar tomorrow? Email the team a summary.'),
  ('<div class="e tl"><div class="k kt">SEES</div><div class="v">The tools its servers offer</div></div>','The AI sees which tools its connected servers offer.'),
  ('<div class="e tl"><div class="k ka">CALLS</div><div class="v">Calendar server → gets tomorrow\'s events</div></div>','It calls the calendar server, and gets tomorrow\'s events.'),
  ('<div class="e tl"><div class="k ko">ASKS</div><div class="v">Shows you the draft email</div></div>','It writes the email, and shows it to you first.'),
  ('<div class="e tl"><div class="k kd">SENDS</div><div class="v">Email server → sent ✓</div></div>','Once you approve, it sends it, through the email server.')]),
 ('',[('<div class="e tag">Why it matters</div>',None),
  ('<div class="e h2" style="font-size:92px">MCP gives agents their <span class="g">hands.</span></div>','Remember: an agent is a brain, plus tools. M C P is how agents get their hands.'),
  ('<div class="e p">✓ Build a connector once, use it everywhere<br>✓ An open standard, used by many AI apps<br>✓ You choose what it can access</div>','Build a connector once, and use it everywhere. It\'s an open standard, used by many AI apps. And you stay in control of what it can access.')]),
 ('',[('<div class="e tag">Save this</div>',None),
  ('<div class="e h" style="font-size:112px">One AI concept a day.</div>','One AI concept a day.'),
  ('<div class="e h a" style="font-size:112px">Explained calmly.</div>','Explained calmly.'),
  (f'<div class="e p" style="margin-top:56px">Follow <b style="color:#fff">{H}</b><br>Next: prompt vs context</div>','Follow the A.I. whisper. Next up: prompt, versus context.')]),
]
