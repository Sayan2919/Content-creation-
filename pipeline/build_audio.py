"""Step 1: generate the narration and the animated page for one Reel.
Usage: python3 build_audio.py scenes/<name>.py <work-dir>"""
import subprocess, wave, json, array, sys, os, soundfile as sf
HERE=os.path.dirname(os.path.abspath(__file__))
SCENES=sys.argv[1]; WORK=sys.argv[2]; os.makedirs(WORK,exist_ok=True)
sys.path.insert(0,HERE)
import tts
H=json.load(open(os.path.join(HERE,'..','content','site.json')))['handle']
CSS=open(os.path.join(HERE,'template.html')).read().split('<style>')[1].split('</style>')[0]
CSS+='''
.dg{position:relative;width:870px;height:900px}
.bx{position:absolute;background:#151B30;border:3px solid #232B47;border-radius:28px;padding:22px 26px}
.bx .lbl{font-size:24px;margin-bottom:8px}
.bx b{display:block;font-size:44px;font-weight:800;color:#fff;line-height:1.1}
.bx i{display:block;font-style:normal;font-size:30px;color:#C9CEDA;margin-top:6px;line-height:1.3}
svg.e{position:absolute;left:0;top:0}
.al{font-family:'JetBrains Mono';font-size:26px;fill:#8B93A7}
.tl{display:flex;gap:26px;align-items:flex-start;margin-bottom:22px}
.tl .k{flex:none;width:200px;font-family:'JetBrains Mono';font-size:30px;font-weight:700;padding:14px 0;text-align:center;border-radius:16px;letter-spacing:2px}
.tl .v{font-size:42px;line-height:1.3;padding-top:6px}
.kt{background:rgba(124,92,255,.18);color:#B5A6FF}.ka{background:rgba(31,169,113,.2);color:#3DDC97}.ko{background:rgba(255,181,71,.18);color:#FFB547}.kd{background:#1FA971;color:#fff}
'''
def arrow(x1,y1,x2,y2,label=None,lx=0,ly=0,col='#7C5CFF'):
    s=f'<svg class="e" width="870" height="1100"><defs><marker id="m{x1}{y1}" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker></defs><line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="5" marker-end="url(#m{x1}{y1})"/>'
    if label: s+=f'<text class="al" x="{lx}" y="{ly}">{label}</text>'
    return s+'</svg>'
def bx(x,y,w,h,lbl,lc,title,sub='',border=None):
    bs=f'border-color:{border};' if border else ''
    return f'<div class="e bx" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{bs}"><div class="lbl" style="color:{lc}">{lbl}</div><b>{title}</b><i>{sub}</i></div>'
P='<div class="e p" style="{}">{}</div>'
CSS+=""".br{display:flex;align-items:center;gap:22px;margin-bottom:20px}.br .w{flex:none;width:260px;font-size:44px;font-weight:700}.br .bb{height:56px;border-radius:12px}.br .pc{font-family:'JetBrains Mono';font-size:34px;color:#C9CEDA}"""
def bar(word,pct,col,w):
    return f'<div class="e br"><div class="w">{word}</div><div class="bb" style="width:{w}px;background:{col}"></div><div class="pc">{pct}</div></div>'

exec(open(SCENES).read())

GAP,SGAP=0.3,0.6
t=0.3;sr=None;clips=[];out=[];starts=[];n=0;bodies=[]
for st,sc in S:
    starts.append(t);parts=[]
    for html,txt in sc:
        if 'class="e' not in html: parts.append(html);continue
        h=html.replace('class="e',f'data-t="{t:.2f}" class="e',1)
        if txt:
            f=os.path.join(WORK,f'w{n}.wav');n+=1
            a,_sr=tts.speak(txt)
            sf.write(f,a,_sr,subtype='PCM_16')
            w=wave.open(f);sr=w.getframerate();d=w.readframes(w.getnframes());w.close()
            clips.append((t,d));t+=len(d)/2/sr+GAP
        else: t+=0.12
        parts.append(h)
    t+=SGAP;bodies.append((st,parts))
D=t+1.0
for i,(st,parts) in enumerate(bodies):
    x=starts[i+1]-0.35 if i+1<len(starts) else 999
    out.append(f'<div class="sc" style="{st}" data-s="{starts[i]:.2f}" data-x="{x:.2f}">'+'\n'.join(parts)+'</div>')
script=open(os.path.join(HERE,'template.html')).read().split('<script>')[1].split('</script>')[0].replace('const D=29;',f'const D={D:.2f};')
html=f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="glow"></div><div class="bar" id="bar"></div><div class="handle">{H}</div>'+'\n'.join(out)+f'<script>{script}</script></body></html>'
open(os.path.join(WORK,'reel.html'),'w').write(html)
buf=array.array('h',[0]*int(D*sr))
for s0,d in clips:
    a=array.array('h');a.frombytes(d);o=int(s0*sr);buf[o:o+len(a)]=a
w=wave.open(os.path.join(WORK,'voice.wav'),'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(buf.tobytes());w.close()
json.dump({'D':D},open(os.path.join(WORK,'meta.json'),'w'));print('duration',round(D,1))
