# Scenes for the "Vector index types, HNSW and its tuning" Reel. Each element: (html, narration or None).
import random as _r
def step(k,cls,txt): return f'<div class="e tl"><div class="k {cls}">{k}</div><div class="v">{txt}</div></div>'
def card(lbl,col,body,mt=0): return f'<div class="e card" style="border-color:{col};margin-top:{mt}px"><div class="lbl" style="color:{col}">{lbl}</div><div class="p" style="color:#fff">{body}</div></div>'
def sv(inner,h=700): return f'<svg class="e" width="870" height="{h}" style="position:absolute;left:0;top:0">{inner}</svg>'
T=lambda x,y,t,c,s=26,a='middle',w='400':f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="JetBrains Mono" font-weight="{w}" font-size="{s}" fill="{c}">{t}</text>'
g=_r.Random(3)
CL=[(170,150),(450,120),(720,190),(230,450),(560,420),(760,520)]
def pts(cx,cy): return [(cx+g.uniform(-75,75),cy+g.uniform(-60,60)) for _ in range(8)]
P=[pts(*c) for c in CL]
NEAR={3,4}
ALL=sv(''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="#5C6488"/>' for ps in P for x,y in ps)+''.join(f'<circle cx="{cx}" cy="{cy}" r="95" fill="none" stroke="#2A3352" stroke-width="3" stroke-dasharray="8 8"/><text x="{cx}" y="{cy+6}" text-anchor="middle" font-size="26" fill="#8B93A7">+</text>' for cx,cy in CL))
Q=(410,470)
PROBE=sv(''.join(f'<circle cx="{CL[i][0]}" cy="{CL[i][1]}" r="95" fill="#1FA971" fill-opacity=".12" stroke="#3DDC97" stroke-width="5"/>'+''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="#3DDC97"/>' for x,y in P[i]) for i in NEAR)+f'<circle cx="{Q[0]}" cy="{Q[1]}" r="18" fill="#E25C8A"/>'+T(Q[0],Q[1]+150,'search only the 2 nearest clusters','#3DDC97',26))
def bar(n,col): return ''.join(f'<span style="display:inline-block;width:26px;height:26px;border-radius:50%;margin:0 4px;background:{col if i<n else "#2A3352"}"></span>' for i in range(3))
def row(name,col,sp,ac,me,head=False):
    st='font-family:JetBrains Mono;font-size:26px;color:#8B93A7' if head else f'font-size:40px;font-weight:700;color:{col}'
    cell=(lambda v:f'<div style="width:190px;text-align:center;font-family:JetBrains Mono;font-size:24px;color:#8B93A7">{v}</div>') if head else (lambda v:f'<div style="width:190px;text-align:center">{v}</div>')
    vals=(sp,ac,me) if head else (bar(sp,col),bar(ac,col),bar(me,'#E25C8A'))
    return f'<div class="e" style="display:flex;align-items:center;padding:18px 0;border-bottom:2px solid #1B2238"><div style="width:270px;{st}">{name}</div>{"".join(cell(v) for v in vals)}</div>'
S=[
 ('',[('<div class="e tag">AI concepts · explained calmly</div>',None),
  ('<div class="e h" style="font-size:104px">Vector <span class="a">index types</span>, and tuning <span class="a">HNSW</span></div>','Every vector database needs an index. But which one, and how do you tune it?'),
  ('<div class="e p" style="margin-top:56px">Speed, accuracy, memory.<br><b style="color:#fff">Pick two. Then tune.</b></div>','It\'s a trade off: speed, accuracy, and memory.')]),
 ('',[('<div class="e tag">01 · Flat: the brute-force way</div>',None),
  (card('FLAT INDEX','#8B93A7','Compare the query with <b>every</b> vector.<br><span style="color:#C9CEDA">100% exact. No index to build.</span>'),'The simplest is a flat index. Compare the query with every vector. One hundred percent exact.'),
  (card('THE CATCH','#E25C8A','Slower and slower as data grows.<br><span style="color:#C9CEDA">Fine for thousands. Painful for many millions.</span>',14),'But fine for thousands of vectors, painful for millions.'),
  ('<div class="e p" style="margin-top:26px">The fix: <b style="color:#fff">approximate</b> indexes.<br>Check far fewer vectors, lose a tiny bit of accuracy.</div>','Approximate indexes check far fewer vectors, and lose only a little accuracy.')]),
 ('top:230px;bottom:380px',[('<div class="e tag" style="margin-bottom:24px">02 · IVF: search a few clusters</div>',None),
  ('<div class="dg" style="height:1000px">',None),
  (ALL,'I V F, the inverted file index, groups vectors into clusters.'),
  (PROBE,'A query searches only the nearest few clusters.'),
  ('<div class="e card" style="position:absolute;left:0;top:700px;width:870px;box-sizing:border-box;padding:24px 32px"><div class="p" style="margin:0;color:#fff"><b class="g">nprobe</b> = how many clusters to search.<br><span style="color:#C9CEDA">More clusters: more accurate, but slower.</span></div></div>','n probe sets how many. More clusters, more accurate, but slower.'),
  ('</div>',None)]),
 ('',[('<div class="e tag">03 · PQ: compress the vectors</div>',None),
  (card('ORIGINAL VECTOR','#5C6488','<span style="font-family:JetBrains Mono;font-size:32px">[0.12, −0.48, 0.91, 0.33, …]</span><br><span style="color:#C9CEDA">1,536 numbers ≈ 6 KB</span>'),'P Q, product quantisation, shrinks vectors. Fifteen hundred numbers is about six kilobytes.'),
  ('<div class="e p" style="text-align:center;color:#7C5CFF;margin:14px 0">↓ split into chunks, replace each with a short code</div>','P Q splits it into chunks, and swaps each for a short code.'),
  (card('COMPRESSED','#3DDC97','<span style="font-family:JetBrains Mono;font-size:32px">[17, 203, 5, 88, …]</span><br><span style="color:#C9CEDA">≈ 100 bytes: about 60× smaller</span>'),'Now it\'s about a hundred bytes. Sixty times smaller.'),
  ('<div class="e p" style="margin-top:20px">Fits billions of vectors in memory.<br>Often combined: <b style="color:#fff">IVF-PQ</b>.</div>','Often combined with I V F, as I V F P Q.')]),
 ('',[('<div class="e tag">04 · HNSW: the graph</div>',None),
  (card('HIERARCHICAL NAVIGABLE SMALL WORLD','#9B87FF','Every vector links to its neighbours, in layers.<br><span style="color:#C9CEDA">Long jumps on top, small steps at the bottom.</span>'),'H N S W links every vector to its neighbours, in layers. Long jumps on top, small steps at the bottom.'),
  (card('WHY IT\'S POPULAR','#3DDC97','Very fast <b>and</b> very accurate.',14),'Very fast and very accurate, so it\'s the default in most vector databases.'),
  (card('THE COST','#E25C8A','Uses the most memory: vectors + all the links.',14),'The cost is memory: vectors, plus all the links.')]),
 ('',[('<div class="e tag">05 · Side by side</div>',None),
  (row('','',  'SPEED','ACCURACY','MEMORY',True),None),
  (row('Flat','#8B93A7',1,3,2),'Flat: exact, but slow.'),
  (row('IVF','#5CC8FF',2,2,2),'I V F: a good balance.'),
  (row('IVF-PQ','#FFB547',2,1,1),'I V F P Q: tiny memory, a bit less accurate.'),
  (row('HNSW','#9B87FF',3,3,3),'H N S W: fastest and most accurate, but the most memory.'),
  ('<div class="e p" style="margin-top:26px;font-size:32px;color:#8B93A7">Pink dots = memory used (fewer is better)</div>',None)]),
 ('',[('<div class="e tag">06 · The 3 HNSW knobs</div>',None),
  (card('M · LINKS PER NODE','#9B87FF','<b>16</b> to start · more → better, more memory'),'Tuning H N S W comes down to three knobs. M: links per node. Sixteen is a common start. More links, better results, more memory.'),
  (card('efConstruction · BUILD EFFORT','#FFB547','<b>100–200</b> · higher → better graph, slower build',14),'ef construction: effort while building. Higher means a better graph, but a slower build.'),
  (card('efSearch · SEARCH EFFORT','#3DDC97','<b>50–200</b> · higher → better recall, slower',14),'ef search: candidates checked per query. Higher means better recall, but slower. And you can change it any time.')]),
 ('',[('<div class="e tag">07 · A simple tuning recipe</div>',None),
  (step('1','kt','Start: M=16, efConstruction=200'),'A simple recipe. Start with M sixteen, and ef construction two hundred.'),
  (step('2','ka','Measure recall vs a flat search'),'Compare test queries with an exact flat search. That\'s your recall.'),
  (step('3','ko','Raise efSearch until recall hits ~95%+'),'Raise ef search until recall hits around ninety five percent.'),
  (step('4','kd','Still too slow? Rebuild with a higher M'),'Too slow? Rebuild with a higher M.')]),
 ('',[('<div class="e tag">Recap</div>',None),
  (step('FLAT','kt','Exact, but slow at scale'),'To recap. Flat is exact, but slow.'),
  (step('IVF','ka','Search a few clusters'),'I V F searches a few clusters.'),
  (step('PQ','ko','Compress vectors to save memory'),'P Q compresses vectors.'),
  (step('HNSW','kd','Fast + accurate graph: tune M, ef'),'And H N S W is a fast graph. Tune M and ef.')]),
 ('',[('<div class="e tag">Save this</div>',None),
  ('<div class="e h" style="font-size:112px">One AI concept a day.</div>','One AI concept a day.'),
  ('<div class="e h a" style="font-size:112px">Explained calmly.</div>','Explained calmly.'),
  (f'<div class="e p" style="margin-top:56px">Follow <b style="color:#fff">{H}</b></div>','Follow the A.I. whisper.')]),
]
