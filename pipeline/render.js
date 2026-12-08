// Step 2: render the animated page in <work-dir> to numbered JPEG frames (30 fps).
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const work=path.resolve(process.argv[2]);const dir=path.join(work,'frames');
fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
const D=JSON.parse(fs.readFileSync(path.join(work,'meta.json'))).D;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+path.join(work,'reel.html'));await p.evaluate(()=>document.fonts.ready);
for(let i=0;i<30*D;i++){await p.evaluate(t=>render(t),i/30);
await p.screenshot({path:`${dir}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
await b.close();})();
