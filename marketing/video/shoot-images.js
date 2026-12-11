const { chromium } = require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2600,height:1500}});
await p.goto('file://'+path.resolve('images.html'),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const names={thumb:'youtube-thumbnail-1280x720',thumb2:'youtube-thumbnail-main-v2-1280x720',banner:'channel-banner-2560x1440',sq1:'post-photo-to-pdf-1080',sq2:'post-airplane-test-1080',sq3:'post-one-time-pro-1080'};
for(const [id,n] of Object.entries(names)) await p.locator('#'+id).screenshot({path:`out/${n}.png`});
await b.close();})();
