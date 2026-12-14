const { chromium } = require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:1240}});
await p.goto('file://'+path.resolve('receipt.html'),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:'clean.png'});
const boxes=await p.evaluate(()=>[...document.querySelectorAll('.ln')].map(e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height]}));
require('fs').writeFileSync('lines.json',JSON.stringify(boxes));await b.close();})();
