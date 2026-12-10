// Renders the first nine Instagram posts to marketing/instagram/posts/.
// Usage: node marketing/instagram/build.js            (all posts)
//        node marketing/instagram/build.js 04 07      (only posts whose folder starts with these)
// Feed slides are 1080x1350 (4:5). Reel covers are 1080x1920; keep their text inside the
// middle 1080x1440, which is what the profile grid shows.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const root = path.join(__dirname, '../..');
const ui = (n) => 'file://' + path.join(root, 'docs/assets/ui', n + '.png');
const src = (n) => 'file://' + path.join(__dirname, 'src', n);
const ICON = 'file://' + path.join(root, 'docs/assets/icon.png');
const OUT = path.join(__dirname, 'posts');
const TMP = path.join(__dirname, '.build');

const THEMES = {
  navy:   { bg: '#0A1022', glow: 'rgba(255,122,51,.20)', title: '#F7EFE4', body: '#C9CEDC', accent: '#FF7A33', chip: '#141C33', chipText: '#F7EFE4', line: '#26304F' },
  orange: { bg: '#E8500F', glow: 'rgba(255,214,191,.45)', title: '#FFFFFF', body: '#FFE9DC', accent: '#0A1022', chip: '#FFFFFF', chipText: '#0A1022', line: 'rgba(255,255,255,.35)' },
  cream:  { bg: '#FAF6EF', glow: 'rgba(232,80,15,.12)', title: '#0A1022', body: '#3A4359', accent: '#C2410C', chip: '#FFFFFF', chipText: '#0A1022', line: '#E7DDD1' },
};

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const br = (s) => esc(s).replace(/\n/g, '<br>');

function phone(img, { w = 470, rot = 0, style = '' } = {}) {
  return `<div class="phone" style="width:${w}px;height:${Math.round(w * 2)}px;transform:rotate(${rot}deg);${style}">
    <img src="${img}"></div>`;
}

const PLANE = `<svg viewBox="0 0 24 24" width="46" height="46"><path fill="currentColor" d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5z"/></svg>`;

// ---- slide layouts -------------------------------------------------------------------------
// Every slide gets the Scannera mark top-left and, in carousels, "n / total" top-right.
const L = {
  // Headline at the top; art or a phone below it, bleeding off the bottom edge.
  cover: (s) => `<div class="stack cover">
    ${s.kicker ? `<div class="kicker">${br(s.kicker)}</div>` : ''}
    <h1 class="h-cover">${br(s.h)}</h1>
    ${s.sub ? `<p class="sub">${br(s.sub)}</p>` : ''}
    ${s.art ? `<div class="art">${s.art}</div>` : ''}
    ${s.img ? `<div class="art">${phone(s.img, { w: s.pw || 470 })}</div>` : ''}</div>`,

  // Text on the left, vertically centred; phone on the right.
  split: (s) => `<div class="stack split">
    ${s.num ? `<div class="kicker">${esc(s.num)}</div>` : ''}
    <h2 class="h-split">${br(s.h)}${s.pro ? ' <span class="pro">PRO</span>' : ''}</h2>
    <p class="body">${br(s.p)}</p></div>
    ${phone(s.img, { w: 450, rot: 3, style: 'position:absolute;right:64px;top:280px' })}`,

  // Heading and a list of points, centred.
  list: (s) => `<div class="stack">
    ${s.num ? `<div class="kicker">${esc(s.num)}</div>` : ''}
    <h2 class="h-list">${br(s.h)}${s.pro ? ' <span class="pro">PRO</span>' : ''}</h2>
    ${s.p ? `<p class="body">${br(s.p)}</p>` : ''}
    <div class="items">${s.items.map(([t, d]) => `<div class="item"><b>${br(t)}</b>${d ? `<span>${br(d)}</span>` : ''}</div>`).join('')}</div>
    ${s.foot ? `<p class="foot">${br(s.foot)}</p>` : ''}</div>`,

  // One huge number with an icon, then a short line (for "5 things to scan").
  big: (s) => `<div class="stack">
    <div class="bigrow"><div class="bignum">${esc(s.num)}</div><div class="bigicon">${s.icon}</div></div>
    <h2 class="h-big">${br(s.h)}</h2>
    <p class="body big-body">${br(s.p)}</p></div>`,

  // Closing slide: app icon, line, link-in-bio.
  cta: (s) => `<div class="stack cta">
    <img class="cta-icon" src="${ICON}">
    <h2 class="h-cta">${br(s.h)}</h2>
    ${s.p ? `<p class="body">${br(s.p)}</p>` : ''}
    <div class="btn">${esc(s.btn || 'Free on Android · Link in bio')}</div></div>`,

  // Free vs Pro.
  price: (s) => `<div class="stack">
    <h1 class="h-cover">${br(s.h)}</h1>
    <p class="sub">${br(s.sub)}</p>
    <div class="plans">
      ${s.plans.map((p) => `<div class="plan ${p.hi ? 'hi' : ''}">
        <div class="plan-k">${esc(p.k)}</div>
        <div class="plan-price">${esc(p.price)}</div>
        <div class="plan-note">${esc(p.note)}</div>
        <ul>${p.items.map((i) => `<li>${esc(i)}</li>`).join('')}</ul></div>`).join('')}
    </div></div>
    <div class="url">Link in bio</div>`,
};

function page(slide, idx, total, size) {
  const t = THEMES[slide.theme];
  const [W, H] = size;
  return `<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700;800&family=Playfair+Display:wght@700;800&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{width:${W}px;height:${H}px;overflow:hidden;position:relative;font-family:Inter,sans-serif;background:${t.bg};color:${t.body}}
body::before{content:"";position:absolute;right:-260px;top:-300px;width:1000px;height:1000px;border-radius:50%;background:radial-gradient(circle,${t.glow},transparent 65%)}
.frame{position:absolute;left:0;top:${slide.reel ? 240 : 0}px;width:${W}px;height:${slide.reel ? 1440 : H}px}
.mark{position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:14px;font-family:"Playfair Display";font-weight:700;font-size:32px;color:${t.title}}
.mark img{width:52px;height:52px;border-radius:13px}
.count{position:absolute;right:80px;top:84px;font-size:24px;font-weight:700;letter-spacing:.08em;color:${t.accent}}
.kicker{font-size:26px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:${t.accent}}
h1,h2{font-family:"Playfair Display";font-weight:800;color:${t.title};letter-spacing:-.015em;line-height:1.03}
.stack{position:absolute;left:80px;right:80px;top:170px;bottom:130px;display:flex;flex-direction:column;justify-content:center;gap:30px;z-index:2}
.stack.cover{top:200px;bottom:-400px;justify-content:flex-start;gap:28px}
.stack.cover .art{margin-top:40px;align-self:center;position:relative}
.h-cover{font-size:100px}
.sub{font-size:36px;line-height:1.4;color:${t.body}}
.body{font-size:36px;line-height:1.45}
.split{right:auto;width:450px}
.h-split{font-size:78px}
.h-list{font-size:84px}
.items{display:flex;flex-direction:column;gap:22px;margin-top:16px}
.item{background:${t.chip};border-radius:28px;padding:34px 40px;display:flex;flex-direction:column;gap:10px;box-shadow:0 10px 30px rgba(10,16,34,.08)}
.item b{font-size:40px;font-weight:700;color:${t.chipText}}
.item span{font-size:30px;line-height:1.4;color:${slide.theme === 'navy' ? '#A9B0C4' : '#5A6175'}}
.foot{font-size:28px;line-height:1.45;color:${t.body}}
.bigrow{display:flex;justify-content:space-between;align-items:center}
.bignum{font-family:"Playfair Display";font-weight:800;font-size:360px;line-height:.85;color:${t.accent}}
.bigicon{width:260px;height:260px;color:${t.accent}}
.h-big{font-size:104px;margin-top:30px}
.big-body{font-size:42px}
.pro{display:inline-block;vertical-align:middle;font-family:Inter;font-size:24px;font-weight:800;letter-spacing:.1em;padding:8px 16px;border-radius:999px;background:${t.accent};color:${slide.theme === 'orange' ? '#fff' : (slide.theme === 'navy' ? '#0A1022' : '#fff')};position:relative;top:-8px}
.phone{background:#0A1022;border-radius:66px;padding:16px;box-shadow:0 40px 80px rgba(10,16,34,.35),0 0 0 2px rgba(255,255,255,.08);overflow:hidden}
.phone img{width:100%;height:100%;object-fit:cover;object-position:top;border-radius:52px;display:block}
.swipe{position:absolute;right:80px;bottom:72px;font-size:26px;font-weight:700;color:${t.title};background:${t.chip === '#FFFFFF' && slide.theme !== 'cream' ? 'rgba(255,255,255,.18)' : t.chip};padding:16px 28px;border-radius:999px;z-index:3}
.url{position:absolute;right:80px;bottom:72px;font-size:24px;font-weight:700;color:${t.accent};z-index:3}
.cta{align-items:center;text-align:center;gap:40px}
.cta-icon{width:220px;height:220px;border-radius:52px;box-shadow:0 30px 60px rgba(10,16,34,.3)}
.h-cta{font-size:84px}
.btn{margin-top:10px;align-self:center;font-size:32px;font-weight:800;padding:28px 52px;border-radius:999px;background:${t.accent};color:${slide.theme === 'navy' ? '#0A1022' : '#fff'}}
.plans{display:flex;gap:28px;margin-top:30px}
.plan{flex:1;background:#141C33;border-radius:32px;padding:40px 36px;border:2px solid #26304F}
.plan.hi{background:#FF7A33;border-color:#FF7A33}
.plan-k{font-size:28px;font-weight:800;letter-spacing:.14em;color:#FF7A33}
.plan.hi .plan-k{color:#0A1022}
.plan-price{font-family:"Playfair Display";font-weight:800;font-size:80px;color:#F7EFE4;margin-top:10px}
.plan.hi .plan-price{color:#fff}
.plan-note{font-size:28px;color:#A9B0C4;margin-top:4px}
.plan.hi .plan-note{color:#0A1022}
.plan ul{list-style:none;margin-top:30px;display:flex;flex-direction:column;gap:16px}
.plan li{font-size:30px;line-height:1.35;color:#E1E4EC;padding-left:36px;position:relative}
.plan li::before{content:"✓";position:absolute;left:0;font-weight:800;color:#FF7A33}
.plan.hi li{color:#0A1022}
.plan.hi li::before{color:#fff}
.chips{position:absolute;left:80px;right:80px;display:flex;flex-wrap:wrap;gap:18px}
.chip{font-size:30px;font-weight:700;padding:20px 30px;border-radius:999px;background:${t.chip};color:${t.chipText};box-shadow:0 8px 24px rgba(10,16,34,.08)}
.chip.on{background:${t.accent};color:#fff}
${slide.css || ''}
</style></head><body><div class="frame" style="${slide.style || ''}">
<div class="mark"><img src="${ICON}">Scannera</div>
${total > 1 ? `<div class="count">${idx + 1} / ${total}</div>` : ''}
${L[slide.layout](slide)}
${slide.swipe ? `<div class="swipe">Swipe →</div>` : ''}
${slide.url ? `<div class="url">${esc(slide.url)}</div>` : ''}
</div></body></html>`;
}

// ---- the nine posts --------------------------------------------------------------------------
const POSTS = [
  { dir: '01-meet-scannera', slides: [
    { theme: 'navy', layout: 'cover', kicker: 'Meet Scannera', h: 'Paper in.\nFinished PDF out.', sub: 'A document scanner that lives on your phone, not in the cloud.', img: ui('organize'), swipe: true },
    { theme: 'cream', layout: 'split', num: '01', h: 'Scan', p: 'Point the camera. Edges are found and every page is straightened for you.', img: ui('scan') },
    { theme: 'cream', layout: 'split', num: '02', h: 'Copy text', p: 'Turn a photo of a page into text you can copy, search and paste.', img: ui('ocr') },
    { theme: 'cream', layout: 'split', num: '03', h: 'Sign & mark up', pro: true, p: 'Add signatures, stamps, highlights and notes to any PDF.', img: ui('pdf-edit') },
    { theme: 'cream', layout: 'split', num: '04', h: 'QR codes', p: 'Scan any QR code or barcode. Create your own for links and text with Pro.', img: src('qr.png') },
    { theme: 'navy', layout: 'cta', h: 'Everything stays\non your phone.', p: 'No account. No uploads. Works offline.' },
  ]},
  { dir: '02-reel-scan-in-10-seconds', size: [1080, 1920], slides: [
    { theme: 'orange', reel: true, layout: 'cover', kicker: 'Watch', h: 'Paper to PDF\nin 10 seconds.', img: ui('scan'), pw: 430 },
  ]},
  { dir: '03-airplane-mode', slides: [
    { theme: 'navy', layout: 'cover', kicker: 'Privacy', h: 'Airplane mode on.\nScannera still works.', sub: 'Your documents never have to leave your phone.', swipe: true, css: '.stack.cover .art{margin-top:170px;transform:scale(1.3)}',
      art: `<div style="display:flex;white-space:nowrap;align-items:center;gap:34px;background:#141C33;border:2px solid #26304F;border-radius:48px;padding:44px 56px;color:#F7EFE4">
        <div style="width:100px;height:100px;border-radius:50%;background:#FF7A33;color:#0A1022;display:flex;align-items:center;justify-content:center">${PLANE}</div>
        <div style="font-size:44px;font-weight:700">Airplane mode</div>
        <div style="width:150px;height:84px;border-radius:999px;background:#FF7A33;position:relative"><div style="position:absolute;right:8px;top:8px;width:68px;height:68px;border-radius:50%;background:#fff"></div></div></div>` },
    { theme: 'cream', layout: 'split', num: '01', h: 'It runs on your phone', p: 'Scanning, editing, text recognition and PDF export all happen on your device.', img: ui('privacy') },
    { theme: 'cream', layout: 'list', num: '02', h: 'No account. Ever.', items: [['No sign-up', 'Open the app and scan.'], ['No email', 'Nothing to verify, nothing to leak.'], ['No profile', 'Scannera never asks who you are.']], foot: 'A Google sign-in is only needed if you turn on Drive backup.' },
    { theme: 'cream', layout: 'split', num: '03', h: 'Backup is your call', p: 'Google Drive backup is off by default. Turn it on and PDFs go to your own Drive.', img: ui('backup') },
    { theme: 'navy', layout: 'cta', h: 'The documents you least want to lose are the ones you least want to upload.', css: '.h-cta{font-size:68px}' },
  ]},
  { dir: '04-copy-text-from-photos', slides: [
    { theme: 'cream', layout: 'cover', kicker: 'How-to', h: 'Stop retyping.', sub: 'Copy text from any photo, right on your phone.', img: ui('ocr'), swipe: true },
    { theme: 'cream', layout: 'list', num: 'STEP 1', h: 'Choose the script', p: 'Settings → Text recognition',
      items: [['Latin (default)', 'English and other Latin-alphabet languages'], ['Devanagari', 'Hindi and Marathi'], ['Chinese, Japanese, Korean', '']] },
    { theme: 'cream', layout: 'split', num: 'STEP 2', h: 'Scan the page', p: 'Or import the photo from your gallery. Scanning straightens and cleans up the page, which helps recognition.', img: ui('scan') },
    { theme: 'cream', layout: 'split', num: 'STEP 3', h: 'Long-press & copy', p: 'Open the page, long-press the text, drag the handles, then tap Copy.', img: ui('ocr') },
    { theme: 'navy', layout: 'cta', h: 'Try it in\nairplane mode.', p: 'The text is read on your phone, so nothing is sent anywhere. Proofread anything important.' },
  ]},
  { dir: '05-reel-sign-a-pdf', size: [1080, 1920], slides: [
    { theme: 'navy', reel: true, layout: 'cover', kicker: 'Scannera Pro', h: 'Sign a PDF\nwithout printing it.', img: ui('pdf-edit'), pw: 430 },
  ]},
  { dir: '06-many-pages-one-pdf', slides: [
    { theme: 'orange', layout: 'cover', kicker: 'How-to', h: 'Many pages.\nOne PDF.', sub: 'Scan a whole contract or statement into a single file.', swipe: true,
      art: fs.readFileSync(path.join(__dirname, 'src/pages-to-pdf.svg'), 'utf8') },
    { theme: 'cream', layout: 'list', h: 'Before you start',
      items: [['Put the pages in order', 'Take out staples so each sheet lies flat.'], ['Pick one spot', 'Same table, same light, same distance.'], ['Use a dark surface', 'It helps the app find each page’s edges.'], ['Double-sided?', 'Scan the front, flip, scan the back.']] },
    { theme: 'cream', layout: 'split', num: 'STEP 1', h: 'Batch scan', p: 'Page after page, without stopping to save. Each page is found and straightened automatically.', img: ui('scan') },
    { theme: 'cream', layout: 'list', num: 'STEP 2', h: 'Review the set',
      items: [['Fix a crop', 'Drag the corners on any page.'], ['Retake a blurry page', 'Or delete it.'], ['Reorder', 'Move a page that went in out of sequence.']] },
    { theme: 'cream', layout: 'list', num: 'STEP 3', h: 'Pick a filter',
      items: [['Black & White', 'Sharpest text, smallest file.'], ['Magic Color', 'Whitens yellowed paper.'], ['Original', 'Keeps colour for stamps and highlights.']] },
    { theme: 'navy', layout: 'cta', h: 'Export one PDF.', p: 'Free scans have a page limit per scan. Pro makes it unlimited.', btn: 'Save this for your next form' },
  ]},
  { dir: '07-qr-codes', slides: [
    { theme: 'cream', layout: 'split', num: 'QR & barcodes', h: 'Scan any QR.\nMake your own.', css: '.h-split{font-size:72px}', p: 'Every standard QR and barcode format. Create codes for links and text with Pro.', img: src('qr.png'), url: 'Link in bio' },
  ]},
  { dir: '08-five-things-to-scan', slides: [
    { theme: 'orange', layout: 'cover', kicker: 'Save this', h: '5 things to scan today,', sub: 'before the day you need them.', css: '.sub{font-size:64px;font-family:"Playfair Display";font-weight:700;color:#0A1022;line-height:1.1;margin-top:-10px}', swipe: true,
      art: `<div style="width:920px;display:grid;grid-template-columns:1fr 1fr;gap:22px">${['ID copies', 'Receipts', 'Warranties & bills', 'Class notes', 'Medical reports'].map((x, i) => `<div style="background:#fff;border-radius:24px;padding:28px 32px;font-size:34px;font-weight:700;color:#0A1022;${i === 4 ? 'grid-column:span 2' : ''}"><span style="color:#E8500F;margin-right:14px">0${i + 1}</span>${x}</div>`).join('')}</div>` },
    { theme: 'cream', layout: 'big', num: '1', h: 'ID copies', p: 'When a form asks for a copy, it’s already on your phone, not in someone else’s cloud.',
      icon: `<svg viewBox="0 0 120 120" fill="none" stroke="currentColor" stroke-width="6" stroke-linejoin="round"><rect x="8" y="24" width="104" height="72" rx="12"/><circle cx="40" cy="56" r="12"/><path d="M22 84c4-10 32-10 36 0M70 50h28M70 64h20"/></svg>` },
    { theme: 'cream', layout: 'big', num: '2', h: 'Receipts', p: 'Printed receipts fade. A scan doesn’t, and it’s there when you need a refund or a claim.',
      icon: `<svg viewBox="0 0 120 120" fill="none" stroke="currentColor" stroke-width="6" stroke-linejoin="round"><path d="M26 10h68v100l-11-8-11 8-11-8-11 8-11-8-13 8z"/><path d="M40 34h40M40 50h40M40 66h24"/></svg>` },
    { theme: 'cream', layout: 'big', num: '3', h: 'Warranties & bills', p: 'The day something breaks is the day you can’t find the warranty card.',
      icon: `<svg viewBox="0 0 120 120" fill="none" stroke="currentColor" stroke-width="6" stroke-linejoin="round"><path d="M60 8l40 14v32c0 28-18 46-40 58C38 100 20 82 20 54V22z"/><path d="M42 60l12 12 24-26"/></svg>` },
    { theme: 'cream', layout: 'big', num: '4', h: 'Class notes', p: 'Notes and whiteboards become searchable: on-device OCR reads every page, so you can find a word later.',
      icon: `<svg viewBox="0 0 120 120" fill="none" stroke="currentColor" stroke-width="6" stroke-linejoin="round"><path d="M14 22c16-6 32-6 46 4 14-10 30-10 46-4v78c-16-6-32-6-46 4-14-10-30-10-46-4z"/><path d="M60 26v78"/></svg>` },
    { theme: 'cream', layout: 'big', num: '5', h: 'Medical reports', p: 'Every report in one folder, ready for the next doctor’s visit, and private to you.',
      icon: `<svg viewBox="0 0 120 120" fill="none" stroke="currentColor" stroke-width="6" stroke-linejoin="round"><rect x="20" y="14" width="80" height="96" rx="12"/><path d="M60 40v36M42 58h36"/></svg>` },
    { theme: 'navy', layout: 'cta', h: 'Which one have\nyou lost before?', p: 'Tell us in the comments, and save this post for later.' },
  ]},
  { dir: '09-free-vs-pro', slides: [
    { theme: 'navy', layout: 'price', h: 'Pay once,\nor not at all.', sub: 'No subscription. No renewals. No per-scan fees.',
      plans: [
        { k: 'FREE', price: 'US$0', note: 'Start scanning today', items: ['Scan, crop & enhance', 'Copy text (OCR)', 'QR & barcode scanning', 'Basic drawing', 'Small watermark & page limits'] },
        { k: 'PRO', price: 'US$9.99', note: 'One time · lifetime', hi: true, items: ['Unlimited pages & scans', 'No watermark', 'Signatures & form filling', 'QR code generator', 'Google Drive backup'] },
      ] },
  ]},
];

(async () => {
  const only = process.argv.slice(2);
  fs.mkdirSync(TMP, { recursive: true });
  const b = await chromium.launch();
  for (const post of POSTS) {
    if (only.length && !only.some((o) => post.dir.startsWith(o))) continue;
    const size = post.size || [1080, 1350];
    const p = await b.newPage({ viewport: { width: size[0], height: size[1] } });
    const dir = path.join(OUT, post.dir);
    fs.rmSync(dir, { recursive: true, force: true });
    fs.mkdirSync(dir, { recursive: true });
    for (let i = 0; i < post.slides.length; i++) {
      const f = path.join(TMP, `${post.dir}-${i + 1}.html`);
      fs.writeFileSync(f, page(post.slides[i], i, post.slides.length, size));
      await p.goto('file://' + f, { waitUntil: 'networkidle' });
      await p.evaluate(() => document.fonts.ready);
      const name = post.slides.length > 1 ? `${post.dir}-${i + 1}.jpg` : `${post.dir}.jpg`;
      await p.screenshot({ path: path.join(dir, name), type: 'jpeg', quality: 90 });
    }
    await p.close();
    console.log('rendered', post.dir, post.slides.length);
  }
  await b.close();
  fs.rmSync(TMP, { recursive: true, force: true });
})();
