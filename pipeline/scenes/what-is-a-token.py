# Scenes for the "What is a token?" Reel. Each element: (html, narration or None).
TOK='display:inline-block;padding:10px 16px;margin:6px 4px;border-radius:12px;font-size:50px;font-weight:700;font-family:JetBrains Mono'
def tok(t,c): return f'<span style="{TOK};background:{c}33;border:3px solid {c};color:#fff">{t}</span>'
def tid(n,c): return f'<span style="{TOK};font-size:38px;background:#151B30;border:3px solid {c};color:{c}">{n}</span>'
C=['#7C5CFF','#1FA971','#FFB547','#2E9BD6','#E25C8A']
S=[
 ('',[('<div class="e tag">AI concepts · explained calmly</div>',None),
  ('<div class="e h" style="font-size:124px">AI doesn\'t read <span class="o">words.</span></div>','Here\'s something surprising. AI doesn\'t read words.'),
  ('<div class="e h a" style="font-size:124px;margin-top:20px">It reads tokens.</div>','It reads tokens.')]),
 ('',[('<div class="e tag">01 · What is a token?</div>',None),
  ('<div class="e h2">A token is a <span class="a">small chunk</span> of text.</div>','A token is a small chunk of text.'),
  ('<div class="e card"><div class="p">A whole word, part of a word, a space, or punctuation.</div></div>','It can be a whole word, part of a word, or even punctuation.'),
  ('<div class="e card" style="border-color:#7C5CFF"><div class="lbl a">RULE OF THUMB</div><div class="p">1 token ≈ ¾ of a word<br><b style="color:#fff">100 tokens ≈ 75 words</b></div></div>','A handy rule of thumb, in English: a hundred tokens is about seventy five words.')]),
 ('',[('<div class="e tag">02 · How text becomes tokens</div>',None),
  ('<div class="e h2" style="font-size:84px">Meet the <span class="g">tokenizer.</span></div>','This is done by a tool called a tokenizer.'),
  ('<div class="e card"><div class="lbl" style="color:#8B93A7">YOUR TEXT</div><div class="p" style="color:#fff;font-size:56px">"I love tokenization!"</div></div>','Take the sentence: I love tokenization.'),
  ('<div class="e p" style="text-align:center;color:#7C5CFF;margin:-6px 0 6px">↓ split into pieces</div>',None),
  ('<div class="e" style="text-align:center;margin-bottom:10px">'+tok('I',C[0])+tok('␣love',C[1])+tok('␣token',C[2])+tok('ization',C[3])+tok('!',C[4])+'</div>','It gets split into pieces. Common words stay whole. Rarer words, like tokenization, are split into smaller parts.'),
  ('<div class="e p" style="text-align:center;color:#7C5CFF;margin:6px 0">↓ each piece gets a number</div>',None),
  ('<div class="e" style="text-align:center">'+tid(40,C[0])+tid(3021,C[1])+tid(4037,C[2])+tid(2065,C[3])+tid(0,C[4])+'</div>','Then each piece becomes an ID number. Those numbers are what the model actually reads.'),
  ('<div class="e p" style="font-size:34px;color:#8B93A7;margin-top:24px;text-align:center">Example IDs · each model has its own tokenizer</div>',None)]),
 ('',[('<div class="e tag">03 · Why it matters: cost</div>',None),
  ('<div class="e h2" style="font-size:90px">You pay <span class="o">per token.</span></div>','And here\'s why tokens matter. AI companies charge you per token.'),
  ('<div class="e tl"><div class="k kt">INPUT</div><div class="v">Your prompt, files and chat history</div></div>','You pay for input tokens: your prompt, any files, and the chat history.'),
  ('<div class="e tl"><div class="k ka">OUTPUT</div><div class="v">The answer it writes. Usually <b>costs more</b></div></div>','And output tokens: the answer it writes. Output usually costs more.'),
  ('<div class="e card" style="margin-top:28px;border-color:#FFB547"><div class="lbl o">EXAMPLE · $3 / $15 PER MILLION TOKENS</div><div class="p">2,000 in → $0.006<br>500 out → $0.0075<br><b style="color:#fff">≈ 1.4 cents per request</b></div></div>','For example, at three dollars per million input tokens and fifteen per million output, a two thousand token prompt with a five hundred token answer costs about one and a half cents.'),
  ('<div class="e p" style="margin-top:10px">× 10,000 requests a day = <b style="color:#fff">about $135/day</b></div>','Small. But ten thousand times a day, that\'s about a hundred and thirty five dollars.')]),
 ('',[('<div class="e tag">04 · Quick tips</div>',None),
  ('<div class="e h2">Tokens also set the <span class="a">limits.</span></div>','Tokens also set the limits.'),
  ('<div class="e card"><div class="lbl a">CONTEXT WINDOW</div><div class="p">How many tokens the AI can read at once</div></div>','The context window is how many tokens an AI can read at once.'),
  ('<div class="e card" style="border-color:#1FA971"><div class="lbl g">SAVE MONEY</div><div class="p">Shorter prompts · Ask for concise answers · Don\'t resend long files</div></div>','To save money: keep prompts short, ask for concise answers, and don\'t resend long files.')]),
 ('',[('<div class="e tag">Save this</div>',None),
  ('<div class="e h" style="font-size:112px">One AI concept a day.</div>','One AI concept a day.'),
  ('<div class="e h a" style="font-size:112px">Explained calmly.</div>','Explained calmly.'),
  (f'<div class="e p" style="margin-top:56px">Follow <b style="color:#fff">{H}</b><br>Next: what is MCP?</div>','Follow the A.I. whisper. Next up: what is M C P?')]),
]
