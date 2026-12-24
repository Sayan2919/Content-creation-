# Scenes for the "Retrieval-augmented tool calling" Reel. Each element: (html, narration or None).
def step(k,cls,txt): return f'<div class="e tl"><div class="k {cls}">{k}</div><div class="v">{txt}</div></div>'
def card(lbl,col,body,mt=0): return f'<div class="e card" style="border-color:{col};margin-top:{mt}px"><div class="lbl" style="color:{col}">{lbl}</div><div class="p" style="color:#fff">{body}</div></div>'
def chip(t,col,score=None):
    sc=f'<span style="color:{col};margin-left:14px">{score}</span>' if score else ''
    return f'<div style="display:flex;justify-content:space-between;border:3px solid {col};border-radius:14px;padding:14px 24px;margin:12px 0;font-family:JetBrains Mono;font-size:32px;color:#fff;background:#151B30"><span>{t}</span>{sc}</div>'
MANY=''.join(f'<span style="display:inline-block;border:2px solid #2A3352;border-radius:10px;padding:6px 12px;margin:5px;font-family:JetBrains Mono;font-size:22px;color:#8B93A7">{t}</span>' for t in
 ['get_order','issue_refund','send_email','book_meeting','get_weather','create_invoice','search_docs','update_crm','post_slack','translate','run_sql','resize_image','track_parcel','refund_policy','cancel_plan','add_note','get_stock','make_chart','…+480 more'])
S=[
 ('',[('<div class="e tag">AI agents · explained calmly</div>',None),
  ('<div class="e h" style="font-size:104px">Retrieval-augmented <span class="a">tool calling</span></div>','Your A.I. agent has five hundred tools. Do you give it all five hundred, every time?'),
  ('<div class="e p" style="margin-top:56px">500 tools. One question.<br><b style="color:#fff">Which ones should the agent even see?</b></div>','No. Here\'s the smarter way. It\'s called retrieval augmented tool calling.')]),
 ('',[('<div class="e tag">01 · The problem</div>',None),
  ('<div class="e card" style="padding:22px 26px"><div class="lbl" style="color:#8B93A7">EVERY TOOL, IN EVERY PROMPT</div>'+MANY+'</div>','Normally, every tool\'s name and description goes into the prompt, on every single request.'),
  (step('COST','kt','500 descriptions = tens of thousands of tokens'),'With five hundred tools, that\'s tens of thousands of tokens, before the user even says anything.'),
  (step('SPEED','ka','Slower answers, every time'),'Every answer gets slower.'),
  (step('ERRORS','ko','Similar tools confuse the model'),'And with so many similar tools, the model picks the wrong one more often.')]),
 ('',[('<div class="e tag">02 · The idea</div>',None),
  ('<div class="e h2" style="font-size:88px">It\'s <span class="a">RAG</span>,<br>but for tools.</div>','The fix is simple. It\'s rag, but for tools.'),
  (card('RAG','#5C6488','Search <b>documents</b> → give the best ones to the LLM',20),'In normal rag, you search documents, and give the best ones to the LLM.'),
  (card('RAG FOR TOOLS','#3DDC97','Search <b>tools</b> → give only the best ones to the LLM',14),'Here, you search your tools instead, and give the LLM only the few it needs.')]),
 ('top:230px;bottom:380px',[('<div class="e tag" style="margin-bottom:24px">03 · How it works</div>',None),
  ('<div class="dg" style="height:1100px">',None),
  (bx(0,0,870,175,'ONCE, AHEAD OF TIME','#8B93A7','Embed every tool description','store them in a vector database',border='#5C6488'),'First, ahead of time, every tool description is turned into an embedding, and stored in a vector database.'),
  (arrow(435,180,435,220,col='#7C5CFF'),None),
  (bx(0,230,870,175,'1 · QUESTION','#FFB547','"Refund my order #4821"','',border='#FFB547'),'Then a question comes in. Refund my order, number forty eight twenty one.'),
  (arrow(435,410,435,450,col='#7C5CFF'),None),
  (bx(0,460,870,175,'2 · TOOL SEARCH','#5CC8FF','Find the most relevant tools','by meaning, not exact words',border='#5CC8FF'),'The question is embedded too, and we search for the tools closest in meaning.'),
  (arrow(435,640,435,680,col='#7C5CFF'),None),
  (bx(0,690,870,175,'3 · LLM SEES ONLY TOP 5','#9B87FF','Picks and calls the right one','',border='#7C5CFF'),'The LLM sees only the top five tools, picks the right one, and calls it.'),
  (arrow(435,870,435,910,col='#7C5CFF'),None),
  (bx(0,920,870,150,'4 · ANSWER','#3DDC97','"Done! Your refund is on its way."','',border='#3DDC97'),'And the user gets the answer.'),
  ('</div>',None)]),
 ('',[('<div class="e tag">04 · What the search returns</div>',None),
  ('<div class="e p" style="margin-bottom:20px">"Refund my order #4821" →</div>','Here\'s what the search returns for that question.'),
  ('<div class="e">'+chip('issue_refund','#3DDC97','0.92')+chip('get_order','#3DDC97','0.88')+chip('refund_policy','#9B87FF','0.81')+chip('track_parcel','#5C6488','0.64')+chip('send_email','#5C6488','0.58')+'</div>','Issue refund. Get order. Refund policy. Plus a couple of weaker matches.'),
  ('<div class="e p" style="margin-top:26px">5 tools instead of 500.<br><b style="color:#fff">The agent calls get_order, then issue_refund.</b></div>','Five tools instead of five hundred. The agent calls get order, then issue refund. Done.')]),
 ('',[('<div class="e tag">05 · Tips that make it work</div>',None),
  (step('DESCRIBE','kt','Great tool descriptions: they are what gets searched'),'A few tips. Write great tool descriptions. They\'re exactly what gets searched.'),
  (step('EXTRA','ka','Retrieve a few extra: top 5 to 10'),'Retrieve a few extra tools, maybe five to ten, so the right one isn\'t missed.'),
  (step('FALLBACK','ko','Give a search_tools tool to look again'),'Give the agent a search tools tool, so it can look again if it needs something else.'),
  (step('FILTER','kd','Group tools by category, filter first'),'And group tools by category, so you can filter before you search.')]),
 ('',[('<div class="e tag">Recap</div>',None),
  (step('PROBLEM','kt','Too many tools = cost, speed, errors'),'So, to recap. Too many tools means more cost, slower answers, and more mistakes.'),
  (step('IDEA','ka','Store tool descriptions in a vector DB'),'Store your tool descriptions in a vector database.'),
  (step('SEARCH','ko','Retrieve the top tools for each question'),'For each question, retrieve only the top few tools.'),
  (step('RESULT','kd','Cheaper, faster, more accurate agents'),'The result: cheaper, faster, and more accurate agents that scale to thousands of tools.')]),
 ('',[('<div class="e tag">Save this</div>',None),
  ('<div class="e h" style="font-size:112px">One AI concept a day.</div>','One AI concept a day.'),
  ('<div class="e h a" style="font-size:112px">Explained calmly.</div>','Explained calmly.'),
  (f'<div class="e p" style="margin-top:56px">Follow <b style="color:#fff">{H}</b></div>','Follow the A.I. whisper.')]),
]
