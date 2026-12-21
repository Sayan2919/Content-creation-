# Scenes for the "Transformer architecture" Reel. Each element: (html, narration or None).
def step(k,cls,txt): return f'<div class="e tl"><div class="k {cls}">{k}</div><div class="v">{txt}</div></div>'
def card(lbl,col,body,mt=0): return f'<div class="e card" style="border-color:{col};margin-top:{mt}px"><div class="lbl" style="color:{col}">{lbl}</div><div class="p" style="color:#fff">{body}</div></div>'
def sv(inner,h=760): return f'<svg class="e" width="870" height="{h}" style="position:absolute;left:0;top:0">{inner}</svg>'
T=lambda x,y,t,c,s=30,a='middle',w='400':f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Inter" font-weight="{w}" font-size="{s}" fill="{c}">{t}</text>'
# attention: "it" looks at every word
WORDS=['The','cat','sat','on','the','mat','because','it','was','tired']
WT={'The':3,'cat':58,'sat':4,'on':2,'the':2,'mat':14,'because':3,'was':5,'tired':9}
YS={w:40+i*70 for i,w in enumerate(WORDS)}
col=lambda w:'#3DDC97' if w=='cat' else ('#9B87FF' if WT.get(w,0)>=9 else '#5C6488')
words=sv(''.join(f'<rect x="20" y="{YS[w]-30}" width="200" height="54" rx="12" fill="#151B30" stroke="{"#E25C8A" if w=="it" else "#2A3352"}" stroke-width="3"/>'+T(120,YS[w]+7,w,'#E25C8A' if w=='it' else '#E6E9F2') for w in WORDS))
itbox=sv(f'<rect x="600" y="{YS["it"]-200}" width="250" height="90" rx="16" fill="#2A1530" stroke="#E25C8A" stroke-width="4"/>'+T(725,YS["it"]-142,'"it"','#E25C8A',40,w='700'))
lines=sv(''.join(f'<line x1="600" y1="{YS["it"]-155}" x2="225" y2="{YS[w]-3}" stroke="{col(w)}" stroke-width="{max(2,WT[w]*0.35):.1f}" opacity="{0.35+WT[w]/90:.2f}"/>'+(T(280,YS[w]+8,f'{WT[w]}%',col(w),28,'start','700') if WT[w]>=9 else '') for w in WT))
S=[
 ('',[('<div class="e tag">AI concepts · explained calmly</div>',None),
  ('<div class="e h" style="font-size:116px">The <span class="a">Transformer</span>, explained</div>','Chat G P T, Claude, Gemini. They\'re all built on the same design. The Transformer.'),
  ('<div class="e p" style="margin-top:56px">One 2017 paper: <b style="color:#fff">"Attention Is All You Need."</b><br>It changed AI forever.</div>','It came from one research paper in 2017, called Attention Is All You Need. Let\'s look inside.')]),
 ('',[('<div class="e tag">01 · The big idea</div>',None),
  (card('BEFORE · RNNs','#5C6488','Read one word at a time.<br><span style="color:#C9CEDA">Slow, and forgot the start of long sentences.</span>'),'Before Transformers, models read text one word at a time. That was slow, and they forgot the start of long sentences.'),
  (card('TRANSFORMER','#3DDC97','Reads <b>every word at once</b>.<br><span style="color:#C9CEDA">Each word can look at every other word.</span>',14),'The Transformer reads every word at once, in parallel. And every word can look at every other word.'),
  ('<div class="e p" style="margin-top:30px">That\'s why it trains fast on GPUs, and <b style="color:#fff">scales to huge models</b>.</div>','That\'s why it trains fast on G P Us, and scales up to huge models.')]),
 ('top:230px;bottom:380px',[('<div class="e tag" style="margin-bottom:24px">02 · The journey of your text</div>',None),
  ('<div class="dg" style="height:1100px">',None),
  (bx(0,0,870,150,'1 · TOKENS','#8B93A7','Text is split into tokens','',border='#5C6488'),'Here\'s the journey your text takes. First, it\'s split into tokens.'),
  (arrow(435,152,435,192,col='#7C5CFF'),None),
  (bx(0,200,870,175,'2 · EMBEDDINGS + POSITION','#FFB547','Each token becomes a vector','plus a tag for where it sits in the sentence',border='#FFB547'),'Each token becomes a vector of numbers, its meaning. Plus a position tag, because reading everything at once loses the word order.'),
  (arrow(435,377,435,417,col='#7C5CFF'),None),
  ('<div class="e bx" style="left:0;top:425px;width:870px;height:420px;border-color:#7C5CFF;border-style:dashed"><div class="lbl" style="color:#B5A6FF">3 · TRANSFORMER BLOCK · REPEATED ×N</div></div>',None),
  (bx(40,480,790,150,'A','#E25C8A','Self-attention','',border='#E25C8A'),'Then comes the heart of it: the Transformer block. Inside, first, self attention.'),
  (arrow(435,632,435,672,col='#7C5CFF'),None),
  (bx(40,680,790,150,'B','#5CC8FF','Feed-forward network','',border='#5CC8FF'),'Then a feed forward network. And this block is stacked again and again.'),
  (arrow(435,847,435,887,col='#7C5CFF'),None),
  (bx(0,895,870,175,'4 · OUTPUT','#3DDC97','Next-token probabilities','the most likely next word',border='#3DDC97'),'Finally, the output: a probability for every possible next token.'),
  ('</div>',None)]),
 ('top:230px;bottom:380px',[('<div class="e tag" style="margin-bottom:24px">03 · Self-attention</div>',None),
  ('<div class="dg" style="height:1100px">',None),
  (words,'Let\'s zoom in on self attention. Take this sentence: the cat sat on the mat, because it was tired.'),
  (itbox,'What does "it" mean? The cat, or the mat?'),
  (lines,'Self attention lets "it" look at every other word, and score how relevant each one is. "Cat" gets the most attention. So the model knows "it" means the cat.'),
  ('<div class="e card" style="position:absolute;left:0;top:760px;width:870px;box-sizing:border-box;padding:24px 32px"><div class="p" style="margin:0;color:#fff;font-size:36px">Each word asks a <b style="color:#E25C8A">Query</b>: what am I looking for?<br>Each word offers a <b style="color:#FFB547">Key</b>: what do I contain?<br>Matches share their <b style="color:#3DDC97">Value</b>: the actual meaning.</div></div>','Under the hood, each word asks a query: what am I looking for? Each word offers a key: what do I contain? And the best matches share their value, their meaning.'),
  ('</div>',None)]),
 ('',[('<div class="e tag">04 · Many heads, many layers</div>',None),
  (card('MULTI-HEAD ATTENTION','#E25C8A','Many "heads" look at once.<br><span style="color:#C9CEDA">Grammar, meaning, references…</span>'),'And it doesn\'t do this just once. Many attention heads run side by side. One might track grammar, another meaning, another who "it" refers to.'),
  (card('FEED-FORWARD','#5CC8FF','Processes each word.<br><span style="color:#C9CEDA">Stores much of the knowledge.</span>',14),'Then the feed forward network processes each word on its own. That\'s where a lot of the model\'s knowledge lives.'),
  (card('STACKED DEEP','#7C5CFF','Dozens of blocks, stacked.<br><span style="color:#C9CEDA">Early: grammar. Later: meaning.</span>',14),'And big models stack dozens of these blocks. Early layers learn grammar. Later layers learn meaning, and reasoning.')]),
 ('',[('<div class="e tag">05 · One word at a time</div>',None),
  ('<div class="e card"><div class="lbl" style="color:#8B93A7">INPUT</div><div class="p" style="color:#fff">"The cat sat on the mat because it was …"</div></div>','At the end, the model looks at your text so far,'),
  ('<div class="e" style="margin-top:20px">'+''.join(f'<div style="display:flex;align-items:center;gap:20px;margin:14px 0"><div style="width:190px;font-size:40px;color:#fff;font-weight:700">{w}</div><div style="height:44px;width:{p*9}px;background:{c};border-radius:10px"></div><div style="font-family:JetBrains Mono;font-size:34px;color:{c}">{p}%</div></div>' for w,p,c in [('tired',62,'#3DDC97'),('hungry',21,'#9B87FF'),('sleepy',11,'#9B87FF'),('happy',6,'#5C6488')])+'</div>','and gives every possible next word a probability. Tired, sixty two percent. Hungry, twenty one.'),
  ('<div class="e p" style="margin-top:24px">Pick one → add it → <b style="color:#fff">repeat</b>.<br>That\'s how every chatbot writes.</div>','It picks one, adds it to the text, and repeats. Word by word. That\'s how every chatbot writes its answer.')]),
 ('',[('<div class="e tag">Recap</div>',None),
  (step('1','kt','Text → tokens → vectors + position'),'So, to recap. Text becomes tokens, then vectors, with their positions.'),
  (step('2','ka','Self-attention: words look at each other'),'Self attention lets every word look at every other word.'),
  (step('3','ko','Feed-forward + stack many blocks'),'Feed forward layers add knowledge, and the blocks are stacked deep.'),
  (step('4','kd','Predict the next token, repeat'),'Then it predicts the next token, and repeats.')]),
 ('',[('<div class="e tag">Save this</div>',None),
  ('<div class="e h" style="font-size:112px">One AI concept a day.</div>','One AI concept a day.'),
  ('<div class="e h a" style="font-size:112px">Explained calmly.</div>','Explained calmly.'),
  (f'<div class="e p" style="margin-top:56px">Follow <b style="color:#fff">{H}</b></div>','Follow the A.I. whisper.')]),
]
