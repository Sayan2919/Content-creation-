# Scenes for the "What happens inside a vector database" Reel. Each element: (html, narration or None).
import random as _r
_g=_r.Random(7)
SW,SH=870,820
def svg(inner,h=SH): return f'<svg class="e" width="{SW}" height="{h}" style="position:absolute;left:0;top:0">{inner}</svg>'
CL=[('Refunds','#9B87FF',250,260),('Shipping','#3DDC97',640,230),('Pricing','#FFB547',470,620)]
PTS={}
def cluster(name,col,cx,cy):
    pts=[(cx+_g.uniform(-110,110),cy+_g.uniform(-90,90)) for _ in range(9)]; PTS[name]=pts
    dots=''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{col}" opacity=".85"/>' for x,y in pts)
    return svg(dots+f'<text x="{cx}" y="{cy-125}" text-anchor="middle" font-family="JetBrains Mono" font-size="30" fill="{col}">{name.upper()}</text>')
CLS=[cluster(*c) for c in CL]
Q=(300,300)
near=sorted(PTS['Refunds'],key=lambda p:(p[0]-Q[0])**2+(p[1]-Q[1])**2)[:3]
QPT=svg(f'<circle cx="{Q[0]}" cy="{Q[1]}" r="22" fill="#E25C8A"/><circle cx="{Q[0]}" cy="{Q[1]}" r="38" fill="none" stroke="#E25C8A" stroke-width="3" opacity=".6"/><text x="{Q[0]+40}" y="{Q[1]+10}" font-family="JetBrains Mono" font-size="30" fill="#E25C8A">YOUR QUESTION</text>')
NEAR=svg(''.join(f'<line x1="{Q[0]}" y1="{Q[1]}" x2="{x:.0f}" y2="{y:.0f}" stroke="#fff" stroke-width="3" stroke-dasharray="8 6"/><circle cx="{x:.0f}" cy="{y:.0f}" r="20" fill="none" stroke="#fff" stroke-width="4"/>' for x,y in near))
# HNSW layers
LY=[(0,'LAYER 2 · FEW POINTS · LONG JUMPS',6),(270,'LAYER 1 · MORE POINTS',14),(540,'LAYER 0 · EVERY POINT',34)]
def band(y,label,n,seed):
    g=_r.Random(seed); dots=''.join(f'<circle cx="{g.uniform(40,830):.0f}" cy="{y+g.uniform(70,200):.0f}" r="9" fill="#5C6488"/>' for _ in range(n))
    return svg(f'<rect x="0" y="{y}" width="870" height="230" rx="22" fill="#151B30" stroke="#232B47" stroke-width="3"/><text x="24" y="{y+42}" font-family="JetBrains Mono" font-size="26" fill="#8B93A7">{label}</text>'+dots,800)
BANDS=[band(y,l,n,i) for i,(y,l,n) in enumerate(LY)]
def path(pts,col,drop=None):
    s=''
    if drop: s+=f'<line x1="{drop[0]}" y1="{drop[1]}" x2="{pts[0][0]}" y2="{pts[0][1]}" stroke="{col}" stroke-width="3" stroke-dasharray="6 8"/>'
    s+=f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{col}" stroke-width="5"/>'
    s+=''.join(f'<circle cx="{x}" cy="{y}" r="14" fill="{col}"/>' for x,y in pts)
    return svg(s,800)
P2=[(90,150),(520,120),(700,170)]; P1=[(700,400),(560,360),(470,410)]; P0=[(470,670),(420,640),(395,690)]
TARGET=svg(f'<circle cx="395" cy="690" r="30" fill="none" stroke="#3DDC97" stroke-width="5"/><text x="440" y="755" font-family="JetBrains Mono" font-size="28" fill="#3DDC97">NEAREST ✓</text>',800)
S=[
 ('',[('<div class="e tag">AI concepts · explained calmly</div>',None),
  ('<div class="e h" style="font-size:120px">Inside a <span class="a">vector database</span></div>','What actually happens inside a vector database, when AI searches it?'),
  ('<div class="e p" style="margin-top:56px">Millions of passages.<br><b style="color:#fff">The best ones found in milliseconds.</b></div>','It searches millions of passages, and finds the best ones in milliseconds. Here\'s how.')]),
 ('',[('<div class="e tag">00 · Before any question</div>',None),
  ('<div class="e h2" style="font-size:84px">Every chunk is stored as <span class="a">numbers.</span></div>','First, before you ask anything, every chunk of your documents is stored as numbers.'),
  ('<div class="e card"><div class="lbl" style="color:#8B93A7">EACH ROW IN THE DATABASE</div><div class="p" style="font-family:JetBrains Mono;font-size:36px;line-height:1.6"><span style="color:#B5A6FF">id:</span> 4821<br><span style="color:#B5A6FF">text:</span> "Refunds within 30 days…"<br><span style="color:#B5A6FF">vector:</span> [0.12, −0.48, 0.91, …]<br><span style="color:#B5A6FF">metadata:</span> {source: policy.pdf}</div></div>','Each row has the original text, some metadata, and a vector: a long list of numbers, often hundreds or thousands of them, that captures the meaning.'),
  ('<div class="e p" style="margin-top:20px">Plus an <b style="color:#fff">index</b>: a map that makes searching fast.</div>','The database also builds an index. A map that makes searching fast. We\'ll come back to that.')]),
 ('',[('<div class="e tag">01 · Your question becomes a vector</div>',None),
  ('<div class="e card" style="border-color:#FFB547"><div class="lbl o">YOU ASK</div><div class="p" style="color:#fff">"Can I get my money back?"</div></div>','Step one. You ask a question. Can I get my money back?'),
  ('<div class="e p" style="text-align:center;color:#7C5CFF;margin:0 0 20px">↓ same embedding model</div>',None),
  ('<div class="e card" style="border-color:#E25C8A"><div class="lbl" style="color:#E25C8A">QUERY VECTOR</div><div class="p" style="font-family:JetBrains Mono;font-size:40px;color:#fff">[0.10, −0.44, 0.87, …]</div></div>','Your question goes through the same embedding model, and becomes a vector too.')]),
 ('top:230px;bottom:380px',[('<div class="e tag" style="margin-bottom:24px">02 · Finding neighbours in "meaning space"</div>',None),
  ('<div class="dg" style="height:820px">',None),
  (CLS[0],'Think of every vector as a point in space. Passages about refunds sit close together.'),
  (CLS[1],'Passages about shipping sit somewhere else.'),
  (CLS[2],'And pricing, somewhere else again.'),
  (QPT,'Your question lands right here, next to the refund passages, even though it never used the word refund.'),
  (NEAR,'The database finds its nearest neighbours: the points closest in meaning. Closeness is usually measured with cosine similarity.'),
  ('</div>',None)]),
 ('',[('<div class="e tag">03 · The speed problem</div>',None),
  ('<div class="e card"><div class="lbl" style="color:#8B93A7">BRUTE FORCE</div><div class="p">Compare the question with <b style="color:#fff">all 10 million</b> vectors<br>Exact, but too slow at scale</div></div>','But there\'s a problem. Comparing your question with all ten million vectors gives the exact answer, but it\'s far too slow.'),
  ('<div class="e card" style="border-color:#1FA971"><div class="lbl g">APPROXIMATE NEAREST NEIGHBOUR (ANN)</div><div class="p">Use the <b style="color:#fff">index</b> to check only a tiny fraction<br>Almost as accurate, much faster</div></div>','So vector databases use approximate nearest neighbour search. The index lets them check only a tiny fraction of the vectors, and still find almost exactly the same results.')]),
 ('top:230px;bottom:380px',[('<div class="e tag" style="margin-bottom:24px">04 · How the index searches: HNSW</div>',None),
  ('<div class="dg" style="height:800px">',None),
  (BANDS[0],'A popular index is called H N S W. It works like a map with layers. The top layer has only a few points.'),
  (BANDS[1],'The layer below has more.'),
  (BANDS[2],'And the bottom layer has every point.'),
  (path(P2,'#9B87FF'),'The search starts at the top, taking long jumps toward the question. Like driving on a highway.'),
  (path(P1,'#5CC8FF',drop=P2[-1]),'Then it drops down a layer, and takes shorter steps. Like main roads.'),
  (path(P0,'#3DDC97',drop=P1[-1]),'Then down to the bottom layer, for the final small steps. Like local streets.'),
  (TARGET,'And it arrives at the nearest neighbours, after checking only a handful of points.'),
  ('</div>',None)]),
 ('',[('<div class="e tag">05 · Filter, score, return</div>',None),
  ('<div class="e tl"><div class="k kt">FILTER</div><div class="v">Apply metadata rules, e.g. source = policy.pdf</div></div>','Step five. It applies any metadata filters, like: only search the policy documents.'),
  ('<div class="e tl"><div class="k ka">SCORE</div><div class="v">Each match gets a similarity score</div></div>','Each match gets a similarity score.'),
  ('<div class="e card" style="margin-top:20px;border-color:#1FA971"><div class="lbl g">TOP 3 RESULTS</div><div class="p" style="font-family:JetBrains Mono;font-size:34px;line-height:1.6;color:#fff">0.91 · "Refunds within 30 days…"<br>0.87 · "Money-back guarantee…"<br>0.84 · "How to request a refund…"</div></div>','And the top results come back, with their text and scores, ready for a re ranker, or straight to the AI.')]),
 ('',[('<div class="e tag">Recap</div>',None),
  ('<div class="e tl"><div class="k kt">1</div><div class="v">Question → vector</div></div>','So, to recap. Your question becomes a vector.'),
  ('<div class="e tl"><div class="k ka">2</div><div class="v">Index jumps toward its neighbours</div></div>','The index jumps quickly toward its nearest neighbours.'),
  ('<div class="e tl"><div class="k ko">3</div><div class="v">Filter and score the matches</div></div>','The matches are filtered and scored.'),
  ('<div class="e tl"><div class="k kd">4</div><div class="v">Top results → the AI</div></div>','And the best ones are handed to the AI. All in a few milliseconds.')]),
 ('',[('<div class="e tag">Save this</div>',None),
  ('<div class="e h" style="font-size:112px">One AI concept a day.</div>','One AI concept a day.'),
  ('<div class="e h a" style="font-size:112px">Explained calmly.</div>','Explained calmly.'),
  (f'<div class="e p" style="margin-top:56px">Follow <b style="color:#fff">{H}</b></div>','Follow the A.I. whisper.')]),
]
