// node still.js file.html out.png w h seconds
const { chromium } = require('playwright');const path=require('path');
(async()=>{const [f,o,w,h,...ts]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w,height:+h}});
await p.goto('file://'+path.resolve(f),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
for(const t of ts){await p.evaluate(t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t*1000}),+t);await p.screenshot({path:o.replace('.png',`-${t}.png`)});}
await b.close();})();
