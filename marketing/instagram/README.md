# Instagram

- `avatar-1080.png` is the profile picture (source: `avatar.svg`).
- `posts/` holds the first nine posts, one folder each. Carousel slides are
  numbered in upload order (`-1.jpg` first).
- `overview.jpg` shows every slide on one sheet.

Re-render after changing any wording in `build.js`:

```bash
node marketing/instagram/build.js          # all posts
node marketing/instagram/build.js 04 07    # only posts 04 and 07
```

Feed slides are 1080×1350 (4:5). The two reel covers are 1080×1920. Their text
sits inside the middle 1080×1440, which is the part the profile grid shows.
App screens come from `docs/assets/ui/`. The QR screen (`src/qr.png`) is cropped
from store screenshot 7.

## Posting order and captions

Post 01–03 before following anyone, then three a week. Share each post to
your Story too. Use 3–5 hashtags per post, rotating through: `#pdfscanner
#documentscanner #androidapps #productivityapps #studytips #ocr #paperless
#privacyfirst`.

Facts used on the slides come from scannera.in (home page FAQ and pricing).
Signing and the QR generator are Pro features, and the generator makes codes for
links and text only, so keep any new copy in line with that.

### 01 · Meet Scannera (carousel, 6)
> Paper in. Finished PDF out. 📄
> Scannera turns your phone into a document scanner: scan, copy text from
> photos, sign PDFs, and scan QR codes.
> Everything stays on your phone. 🔒 No account, no uploads, works offline.
> Free on Android, link in bio.

### 02 · Paper to PDF in 10 seconds (reel)
The image is the cover. Film the reel as a screen recording: open Scannera,
point it at a page, let it auto-crop, save as PDF. Put short on-screen text on
each step and use a trending sound. Keep it under 15 seconds.
> From paper to PDF before your coffee cools ☕
> Save this for the next time someone asks for "a scanned copy".

### 03 · Airplane mode (carousel, 5)
> Turn on airplane mode. Scannera still works. ✈️
> Scanning, text recognition and PDF export all happen on your phone.
> No account. No uploads. Drive backup only if you switch it on.
> The documents you least want to lose are the ones you least want to upload.

### 04 · Copy text from photos (carousel, 5)
> Stop retyping. 📸 → 📝
> Copy text from any photo, right on your phone, including Hindi and Marathi.
> Swipe for the 3 steps 👉

### 05 · Sign a PDF without printing it (reel)
The image is the cover. Screen-record opening a PDF, placing a saved signature,
and sharing it.
> No printer. No scanner. No pen. ✍️
> Sign and send a PDF straight from your phone with Scannera Pro.

### 06 · Many pages, one PDF (carousel, 6)
> 10 pages → 1 clean PDF. Here's how 👉
> Save this for your next contract, form or assignment.

### 07 · QR codes (single)
> Scan any QR code or barcode in a second. 🔳
> With Pro, make your own QR codes for links and text.

### 08 · 5 things to scan today (carousel, 7)
> 5 things you should scan today, before you need them 👇
> Which one have you lost before? Tell us in the comments.

### 09 · Free vs Pro (single)
> Pay once, or not at all. 🙌
> Scannera is free to use. Pro is a one-time US$9.99 (your local price is shown
> in the app): no subscription, no renewals.
> Link in bio.
