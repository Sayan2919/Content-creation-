# Scenes for the "Types of attention" Reel. Each element: (html, narration or None).
def step(k,cls,txt): return f'<div class="e tl"><div class="k {cls}">{k}</div><div class="v">{txt}</div></div>'
def card(lbl,col,body,mt=0): return f'<div class="e card" style="border-color:{col};margin-top:{mt}px"><div class="lbl" style="color:{col}">{lbl}</div><div class="p" style="color:#fff">{body}</div></div>'
def sv(inner,h=900): return f'<svg class="e" width="870" height="{h}" style="position:absolute;left:0;top:0">{inner}</svg>'
T=lambda x,y,t,c,s=28,a='middle',w='400',f='JetBrains Mono':f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="{f}" font-weight="{w}" font-size="{s}" fill="{c}">{t}</text>'
TOK=['The','cat','sat','on','a','mat']
def grid(x0,y0,ok,col,title,sub,c=58):
    s=T(x0+3*c,y0-60,title,col,30,w='700',f='Inter')+T(x0+3*c,y0-24,sub,'#8B93A7',24)
    for r in range(6):
        for k in range(6):
            on=ok(r,k)
            s+=f'<rect x="{x0+k*c}" y="{y0+r*c}" width="{c-6}" height="{c-6}" rx="8" fill="{col if on else "#151B30"}" opacity="{0.35+0.6*((r*7+k*3)%5)/4 if on else 1}" stroke="#2A3352" stroke-width="2"/>'
    s+=T(x0+3*c,y0+6*c+40,'← looks at →','#8B93A7',22)
    return sv(s)
FULL=grid(40,120,lambda r,k:True,'#9B87FF','Self-attention','sees every word')
CAUSAL=grid(480,120,lambda r,k:k<=r,'#3DDC97','Causal','only earlier words')
WINDOW=grid(250,120,lambda r,k:0<=r-k<=1,'#FFB547','Sliding window','only nearby words')
def chips(words,y,col,x0,w=230,gap=30):
    return ''.join(f'<rect x="{x0+i*(w+gap)}" y="{y}" width="{w}" height="70" rx="14" fill="#151B30" stroke="{col}" stroke-width="3"/>'+T(x0+i*(w+gap)+w/2,y+46,t,'#fff',32,f='Inter') for i,t in enumerate(words))
EN=sv(T(435,40,'ENGLISH · ENCODER','#5CC8FF',26)+chips(['The','cat','sleeps'],70,'#5CC8FF',45),700)
FR=sv(T(435,540,'FRENCH · DECODER','#FFB547',26)+chips(['Le','chat','dort'],440,'#FFB547',45),700)
X=sv(''.join(f'<line x1="435" y1="440" x2="{160+i*260}" y2="140" stroke="{c}" stroke-width="{w}" opacity="{o}"/>' for i,(c,w,o) in enumerate([('#5C6488',3,.6),('#E25C8A',12,1),('#5C6488',3,.6)]))+f'<rect x="305" y="440" width="230" height="70" rx="14" fill="#2A1530" stroke="#E25C8A" stroke-width="4"/>'+T(420,486,'chat','#E25C8A',32,w='700',f='Inter'),700)
S=[
 ('',[('<div class="e tag">AI concepts · explained calmly</div>',None),
  ('<div class="e h" style="font-size:116px">Types of <span class="a">attention</span></div>','Attention is the heart of every Transformer. But there isn\'t just one kind.'),
  ('<div class="e p" style="margin-top:56px">Same idea, different rules for<br><b style="color:#fff">who can look at whom.</b></div>','They all share one idea, but with different rules, for who can look at whom.')]),
 ('',[('<div class="e tag">00 · Quick refresher</div>',None),
  (card('ATTENTION','#7C5CFF','Each word <b>scores</b> the other words,<br>then <b>mixes in</b> the useful ones.'),'Quick refresher. In attention, each word scores how relevant the other words are, then mixes in information from the useful ones.'),
  ('<div class="e p" style="margin-top:30px">Think of it as a grid:<br><b style="color:#fff">rows look at columns.</b></div>','You can draw it as a grid. Each row is a word, looking at the columns.')]),
 ('top:230px;bottom:380px',[('<div class="e tag" style="margin-bottom:24px">01 · Self vs causal attention</div>',None),
  ('<div class="dg" style="height:1000px">',None),
  (FULL,'Type one: self attention. Every word looks at every other word in the same text, before and after it. Models like BERT use this to understand text.'),
  (CAUSAL,'Type two: causal, or masked, self attention. Each word can only look at the words before it. No peeking at the future.'),
  ('<div class="e card" style="position:absolute;left:0;top:640px;width:870px;box-sizing:border-box;padding:24px 32px;border-color:#1FA971"><div class="p" style="margin:0;color:#fff">Causal attention powers chatbots like <b class="g">GPT</b>.<br><span style="color:#C9CEDA">They write one word at a time, so they can\'t see ahead.</span></div></div>','This is what chatbots like G P T use. They write one word at a time, so they must not see the words that come next.'),
  ('</div>',None)]),
 ('top:230px;bottom:380px',[('<div class="e tag" style="margin-bottom:24px">02 · Cross-attention</div>',None),
  ('<div class="dg" style="height:1000px">',None),
  (EN,'Type three: cross attention. Here, one sequence looks at a different sequence. Say we translate English into French.'),
  (FR,'While writing French,'),
  (X,'each French word looks back at the English sentence. "Chat" pays the most attention to "cat".'),
  ('<div class="e card" style="position:absolute;left:0;top:620px;width:870px;box-sizing:border-box;padding:24px 32px"><div class="p" style="margin:0;color:#fff">Also how <b class="a">image generators</b> follow your prompt:<br><span style="color:#C9CEDA">the image looks at your text.</span></div></div>','It\'s also how many image generators follow your prompt. The image being drawn looks at your text.'),
  ('</div>',None)]),
 ('',[('<div class="e tag">03 · Multi-head attention</div>',None),
  (card('MANY HEADS, IN PARALLEL','#E25C8A','Each head learns its own pattern:<br><span style="color:#C9CEDA">grammar · meaning · who "it" refers to</span>'),'Type four: multi head attention. Instead of one attention, many heads run in parallel. Each learns its own pattern. One tracks grammar, another meaning, another who "it" refers to.'),
  (card('THEN COMBINED','#7C5CFF','All heads\' results are merged into one.',16),'Then all their results are merged together.'),
  ('<div class="e p" style="margin-top:30px">Every modern LLM uses this.</div>','Every modern LLM uses this.')]),
 ('top:230px;bottom:380px',[('<div class="e tag" style="margin-bottom:24px">04 · The cost problem</div>',None),
  ('<div class="dg" style="height:1000px">',None),
  ('<div class="e card" style="position:absolute;left:0;top:0;width:870px;box-sizing:border-box;padding:24px 32px;border-color:#E25C8A"><div class="p" style="margin:0;color:#fff">Every word × every word<br><span style="color:#C9CEDA">1,000 tokens → 1 million pairs<br>100,000 tokens → 10 billion pairs</span></div></div>','But there\'s a problem. Every word is compared with every word. A thousand tokens means a million pairs. A hundred thousand tokens? Ten billion.'),
  ('<div class="e" style="position:absolute;left:0;top:260px;width:870px;height:620px">'+WINDOW.replace('class="e" ','')+'</div>','So, type five: sliding window attention. Each word only looks at its nearby words. Much cheaper for long text.'),
  ('</div>',None)]),
 ('',[('<div class="e tag">05 · More speed tricks</div>',None),
  (step('GQA','kt','Grouped-query: heads share keys and values'),'There are more speed tricks too. Grouped query attention: heads share their keys and values, so the model uses far less memory.'),
  (step('MQA','ka','Multi-query: all heads share one set'),'Multi query attention takes it further: all heads share just one set.'),
  (step('FLASH','ko','FlashAttention: same math, smarter on the GPU'),'And Flash Attention does the exact same math, but organised smarter on the G P U, so it runs much faster.'),
  ('<div class="e p" style="margin-top:30px">That\'s how models handle <b style="color:#fff">long documents</b> quickly.</div>','These tricks are how today\'s models handle long documents quickly.')]),
 ('',[('<div class="e tag">Recap</div>',None),
  (step('SELF','kt','Every word sees every word'),'So, to recap. Self attention: every word sees every word.'),
  (step('CAUSAL','ka','Only earlier words: for chatbots'),'Causal: only earlier words. That\'s for chatbots.'),
  (step('CROSS','ko','One sequence looks at another'),'Cross attention: one sequence looks at another.'),
  (step('FAST','kd','Multi-head, sliding window, GQA, Flash'),'Plus multi head, and speed tricks like sliding window, grouped query, and Flash Attention.')]),
 ('',[('<div class="e tag">Save this</div>',None),
  ('<div class="e h" style="font-size:112px">One AI concept a day.</div>','One AI concept a day.'),
  ('<div class="e h a" style="font-size:112px">Explained calmly.</div>','Explained calmly.'),
  (f'<div class="e p" style="margin-top:56px">Follow <b style="color:#fff">{H}</b></div>','Follow the A.I. whisper.')]),
]
