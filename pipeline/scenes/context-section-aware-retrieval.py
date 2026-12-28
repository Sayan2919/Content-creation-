# Scenes for the "Context-aware and section-aware retrieval" Reel. Each element: (html, narration or None).
def step(k,cls,txt): return f'<div class="e tl"><div class="k {cls}">{k}</div><div class="v">{txt}</div></div>'
def card(lbl,col,body,mt=0): return f'<div class="e card" style="border-color:{col};margin-top:{mt}px"><div class="lbl" style="color:{col}">{lbl}</div><div class="p" style="color:#fff">{body}</div></div>'
def sv(inner,h=760): return f'<svg class="e" width="870" height="{h}" style="position:absolute;left:0;top:0">{inner}</svg>'
T=lambda x,y,t,c,s=26,a='middle',w='400',f='JetBrains Mono':f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="{f}" font-weight="{w}" font-size="{s}" fill="{c}">{t}</text>'
SECS=[('Leave policy',70,190,'#9B87FF'),('Maternity leave',280,260,'#FFB547'),('Sick leave',560,170,'#5CC8FF')]
def doc(x0,title,tc):
    s=T(x0+195,30,title,tc,26,w='700')
    s+=f'<rect x="{x0}" y="50" width="390" height="700" rx="16" fill="#151B30" stroke="#2A3352" stroke-width="3"/>'
    for name,y,h,c in SECS:
        s+=f'<rect x="{x0+20}" y="{y}" width="12" height="{h-20}" rx="4" fill="{c}"/>'+T(x0+48,y+28,name,c,24,'start','700','Inter')
        s+=''.join(f'<rect x="{x0+48}" y="{y+48+i*30}" width="{300-(i*37)%90}" height="12" rx="6" fill="#2A3352"/>' for i in range((h-70)//30))
    return s
DOCS=sv(doc(0,'','#8B93A7')+doc(480,'','#8B93A7'))
FIXED=sv(''.join(f'<line x1="0" y1="{y}" x2="390" y2="{y}" stroke="#E25C8A" stroke-width="4" stroke-dasharray="12 8"/>' for y in (220,390,560))+T(195,30,'FIXED-SIZE CHUNKS','#E25C8A',26,w='700')+f'<rect x="0" y="0" width="1" height="1" fill="none"/>')
SECT=sv(''.join(f'<rect x="488" y="{y-12}" width="374" height="{h-2}" rx="12" fill="none" stroke="#3DDC97" stroke-width="5"/>' for n,y,h,c in SECS)+T(675,30,'SECTION-AWARE','#3DDC97',26,w='700'))
S=[
 ('',[('<div class="e tag">AI concepts · explained calmly</div>',None),
  ('<div class="e h" style="font-size:104px"><span class="a">Context-aware</span> &amp; <span class="a">section-aware</span> retrieval</div>','Your rag system found the right paragraph, and still gave the wrong answer. Why?'),
  ('<div class="e p" style="margin-top:56px">Chunks lose their context.<br><b style="color:#fff">Here\'s how to give it back.</b></div>','Because chunks lose their context. Here\'s how to give it back.')]),
 ('',[('<div class="e tag">01 · The orphan chunk</div>',None),
  (card('ONE CHUNK, ON ITS OWN','#E25C8A','"Revenue grew 3% compared to the previous quarter."'),'When you split a document into chunks, each chunk is stored on its own. Take this one. Revenue grew three percent, compared to the previous quarter.'),
  (step('?','kt','Which company?'),'Which company?'),
  (step('?','ka','Which quarter? Which year?'),'Which quarter? Which year?'),
  ('<div class="e p" style="margin-top:26px">The answer was in the document title and headings.<br><b style="color:#fff">The chunk never saw them.</b></div>','The answer was in the title and the headings. But the chunk never saw them. So the search can\'t match it, and the LLM can\'t trust it.')]),
 ('top:230px;bottom:380px',[('<div class="e tag" style="margin-bottom:24px">02 · Chunks that cut sections in half</div>',None),
  ('<div class="dg" style="height:1000px">',None),
  (DOCS,'There\'s a second problem. Real documents have sections and headings.'),
  (FIXED,'Fixed size chunking ignores them. It cuts every few hundred words, often right through the middle of a section.'),
  (SECT,'Section aware chunking follows the structure instead. One section, one chunk, or a few chunks that stay inside it.'),
  ('</div>',None)]),
 ('',[('<div class="e tag">03 · Fix 1: Context-aware chunks</div>',None),
  ('<div class="e p" style="margin-bottom:24px">Before storing each chunk, an <b style="color:#fff">LLM reads the whole document</b> and writes a short intro for it.</div>','Fix one: context aware chunks. Before storing each chunk, an LLM reads the whole document, and writes a short intro for that chunk.'),
  (card('ADDED CONTEXT','#3DDC97','<span style="color:#3DDC97">From ACME Corp\'s Q2 2024 report, Financial Results section:</span>'),'Like this. From ACME Corp\'s Q2 2024 report, financial results section.'),
  (card('ORIGINAL CHUNK','#5C6488','"Revenue grew 3% compared to the previous quarter."',12),'Then the original chunk.'),
  ('<div class="e p" style="margin-top:26px">Embed and index them <b style="color:#fff">together</b>.<br>Now "ACME Q2 revenue" finds it.</div>','Both are embedded and indexed together. Now a search for ACME Q2 revenue finds it. In Anthropic\'s tests, this cut failed retrievals by around half.')]),
 ('',[('<div class="e tag">04 · Fix 2: Section-aware chunks</div>',None),
  (card('KEEP THE HEADING PATH','#FFB547','<span style="font-family:JetBrains Mono;font-size:30px;white-space:nowrap">Handbook › Leave › Maternity leave</span>'),'Fix two: section aware chunks. Every chunk keeps its heading path, like a breadcrumb. Handbook, leave policy, maternity leave.'),
  (step('SPLIT','kt','Chunk at section boundaries, not word counts'),'Split at section boundaries, not at a fixed word count.'),
  (step('LABEL','ka','Put the heading path in the text + metadata'),'Put the heading path in the chunk text, and in its metadata.'),
  (step('FILTER','ko','Search only the sections that matter'),'Then you can filter, and search only the sections that matter.')]),
 ('top:230px;bottom:380px',[('<div class="e tag" style="margin-bottom:24px">05 · Small to big</div>',None),
  ('<div class="dg" style="height:900px">',None),
  (bx(0,0,870,175,'1 · SEARCH SMALL','#5CC8FF','Match a small, precise chunk','"26 weeks of paid leave…"',border='#5CC8FF'),'One more trick: small to big. Search with small, precise chunks, because they match questions well.'),
  (arrow(435,180,435,250,col='#7C5CFF'),None),
  (bx(0,260,870,175,'2 · RETURN BIG','#3DDC97','Hand the LLM the whole section','eligibility, dates, how to apply',border='#3DDC97'),'But when one matches, hand the LLM its whole section, so it gets the full picture.'),
  ('<div class="e card" style="position:absolute;left:0;top:490px;width:870px;box-sizing:border-box;padding:24px 32px"><div class="p" style="margin:0;color:#fff">Precise search.<br><b class="g">Complete answers.</b></div></div>','Precise search. Complete answers.'),
  ('</div>',None)]),
 ('',[('<div class="e tag">Recap</div>',None),
  (step('PROBLEM','kt','Chunks lose titles, headings and context'),'So, to recap. Chunks lose their titles, headings, and context.'),
  (step('CONTEXT','ka','Add a short intro to each chunk'),'Context aware: add a short intro to each chunk, before you embed it.'),
  (step('SECTION','ko','Split by sections, keep the heading path'),'Section aware: split by sections, and keep the heading path.'),
  (step('BIG','kd','Search small, return the whole section'),'And search small, but return the whole section.')]),
 ('',[('<div class="e tag">Save this</div>',None),
  ('<div class="e h" style="font-size:112px">One AI concept a day.</div>','One AI concept a day.'),
  ('<div class="e h a" style="font-size:112px">Explained calmly.</div>','Explained calmly.'),
  (f'<div class="e p" style="margin-top:56px">Follow <b style="color:#fff">{H}</b></div>','Follow the A.I. whisper.')]),
]
