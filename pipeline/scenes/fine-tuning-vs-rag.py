# Scenes for the "Fine-tuning vs RAG" Reel. Each element: (html, narration or None).
L,R,W=0,450,420
def lane(x,col,lbl,items):
    out=[]
    for n,(t,sub) in enumerate(items):
        y=60+n*220
        out.append((bx(x,y,W,180,f'{lbl} · {n+1}',col,t,sub,border=col),None))
        if n<len(items)-1: out.append((arrow(x+W//2,y+182,x+W//2,y+217,None,0,0,col),None))
    return out
RAG=lane(L,'#3DDC97','RAG',[('Your documents','kept outside the model'),('Search them','at question time'),('Add to prompt','the best matches'),('Model answers','model unchanged')])
FT=lane(R,'#FFB547','FINE-TUNE',[('Your examples','question → ideal answer'),('Extra training','on hundreds of examples'),('Weights change','the model itself learns'),('Custom model','new version of the AI')])
def grp(items): return '<div class="e" style="position:absolute;left:0;top:0;width:870px;height:900px">'+''.join(h.replace('class="e ','class="').replace('<svg class="e"','<svg style="position:absolute;left:0;top:0"') for h,_ in items)+'</div>'
S=[
 ('',[('<div class="e tag">AI concepts · explained calmly</div>',None),
  ('<div class="e h" style="font-size:132px">Fine-tuning <span class="a">vs</span> RAG</div>','Fine tuning, versus rag.'),
  ('<div class="e p" style="margin-top:56px">Two ways to make AI know <b style="color:#fff">your business.</b></div>','Two ways to make an AI work for your business. And people mix them up all the time.')]),
 ('',[('<div class="e tag">01 · The short version</div>',None),
  ('<div class="e card" style="border-color:#1FA971"><div class="lbl g">RAG</div><div class="p">Gives the AI <b style="color:#fff">information</b> to look up</div></div>','Rag gives the AI information to look up.'),
  ('<div class="e card" style="border-color:#FFB547"><div class="lbl o">FINE-TUNING</div><div class="p">Teaches the AI new <b style="color:#fff">behaviour</b></div></div>','Fine tuning teaches the AI new behaviour.'),
  ('<div class="e p" style="margin-top:20px">One changes what it <b style="color:#fff">reads</b>.<br>The other changes the <b style="color:#fff">model itself</b>.</div>','One changes what it reads. The other changes the model itself.')]),
 ('top:250px;bottom:400px',[('<div class="e tag" style="margin-bottom:24px">02 · How each one works</div>',None),
  ('<div class="dg">',None),
  ('<div class="e" style="position:absolute;left:0;top:0;width:420px;font-family:JetBrains Mono;font-size:32px;color:#3DDC97;text-align:center">RAG</div>',None),
  ('<div class="e" style="position:absolute;left:450px;top:0;width:420px;font-family:JetBrains Mono;font-size:32px;color:#FFB547;text-align:center">FINE-TUNING</div>',None),
  (grp(RAG),'With rag, your documents stay outside the model. When you ask something, it searches them, adds the best matches to the prompt, and the same model answers.'),
  (grp(FT),'With fine tuning, you collect examples of questions and ideal answers. The model gets extra training on them. Its internal weights change, and you end up with a custom version of the AI.'),
  ('</div>',None)]),
 ('',[('<div class="e tag">03 · When to use which</div>',None),
  ('<div class="e card" style="border-color:#1FA971"><div class="lbl g">USE RAG FOR KNOWLEDGE</div><div class="p">Facts that change · Private documents · Answers with sources</div></div>','Use rag for knowledge. Facts that change often, private documents, and answers that need sources.'),
  ('<div class="e card" style="border-color:#FFB547"><div class="lbl o">USE FINE-TUNING FOR BEHAVIOUR</div><div class="p">A consistent tone or style · A fixed output format · A narrow, repeated task</div></div>','Use fine tuning for behaviour. A consistent tone or style, a fixed output format, or one narrow task done over and over.'),
  ('<div class="e p" style="margin-top:20px;font-size:44px">Fine-tuning is <b style="color:#fff">not</b> a good way to add facts: they go out of date, and it can still make things up.</div>','A common mistake: fine tuning is not a good way to add facts. They go out of date, and the model can still make things up.')]),
 ('',[('<div class="e tag">04 · Side by side</div>',None),
  ('<div class="e" style="display:grid;grid-template-columns:1.35fr 1fr 1fr;gap:14px;font-size:40px;align-items:center"><div></div><div style="font-family:JetBrains Mono;font-size:30px;color:#3DDC97">RAG</div><div style="font-family:JetBrains Mono;font-size:30px;color:#FFB547">FINE-TUNE</div></div>',None),
  ('<div class="e card" style="display:grid;grid-template-columns:1.35fr 1fr 1fr;gap:14px;padding:30px 36px"><div class="p" style="color:#8B93A7">Update info</div><div class="p" style="color:#fff">Swap docs</div><div class="p" style="color:#fff">Retrain</div></div>','To update information: with rag, you just swap the documents. With fine tuning, you retrain.'),
  ('<div class="e card" style="display:grid;grid-template-columns:1.35fr 1fr 1fr;gap:14px;padding:30px 36px"><div class="p" style="color:#8B93A7">Shows sources</div><div class="p" style="color:#fff">Yes</div><div class="p" style="color:#fff">No</div></div>','Rag can show its sources. Fine tuning can\'t.'),
  ('<div class="e card" style="display:grid;grid-template-columns:1.35fr 1fr 1fr;gap:14px;padding:30px 36px"><div class="p" style="color:#8B93A7">Effort to start</div><div class="p" style="color:#fff">Lower</div><div class="p" style="color:#fff">Higher</div></div>','And rag is usually easier to start. Fine tuning needs good training data, and more effort.')]),
 ('',[('<div class="e tag">The rule of thumb</div>',None),
  ('<div class="e tl"><div class="k kt">1</div><div class="v">Start with a <b>good prompt</b></div></div>','So here\'s the rule of thumb. Start with a good prompt.'),
  ('<div class="e tl"><div class="k ka">2</div><div class="v">Need your knowledge? Add <b>RAG</b></div></div>','If it needs your knowledge, add rag.'),
  ('<div class="e tl"><div class="k ko">3</div><div class="v">Need consistent behaviour? <b>Fine-tune</b></div></div>','If it needs a consistent behaviour that prompts can\'t fix, fine tune.'),
  ('<div class="e card" style="margin-top:24px;border-color:#7C5CFF"><div class="p">And yes, you can use <b style="color:#fff">both together.</b></div></div>','And yes. Many teams use both together.')]),
 ('',[('<div class="e tag">Save this</div>',None),
  ('<div class="e h" style="font-size:112px">One AI concept a day.</div>','One AI concept a day.'),
  ('<div class="e h a" style="font-size:112px">Explained calmly.</div>','Explained calmly.'),
  (f'<div class="e p" style="margin-top:56px">Follow <b style="color:#fff">{H}</b></div>','Follow the A.I. whisper.')]),
]
