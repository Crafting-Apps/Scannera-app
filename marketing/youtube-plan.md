# Scannera on YouTube: a small plan

## What we make
| Type | Size | Length | How often |
|---|---|---|---|
| Main video (feature tour or a how-to) | 1920×1080 | about 2 min | 1 per month |
| Shorts (one tip each) | 1080×1920 | 30–40 s | 2 per week, on blog post days |
| Community / Instagram / WhatsApp images | 1080×1080 | n/a | 1 per week |

Each blog article gives **1 Short + 1 square image**. The Short teaches the tip and the end card points to the article.

## How the videos are made
Everything is in `marketing/video/`. The scenes are HTML and CSS animations, so editing text is the same as editing a web page.
- `main.html`: the 72-second feature tour
- `shorts.py`: change the `SHORTS` list (hook, 4–5 steps, tip, end card), then run `python3 shorts.py`
- `images.html` + `node shoot-images.js`: the thumbnail, the channel banner and the square posts
- Render: `node render.js <file>.html out/<name>.mp4 <width> <height> <seconds>`

Voiceover: `narration.json` holds the script for every scene. `tts.py` speaks it with the free Kokoro voice (af_heart). `retime.py` and `shorts.py` stretch the scenes to fit the voice. `mix.py` adds an original generated music bed (no copyright claims) and writes SRT captions. `mux.sh` joins audio and video at YouTube's −14 LUFS.
Upload each `.srt` under **Subtitles** in YouTube Studio: captions help viewers who watch muted, and help search.

## Upload 1: main video
**Title:** Scannera: a Private Document Scanner for Android (No Account, Works Offline)

**Description:**
```
Scannera is a document scanner for Android that keeps your scans on your phone. No account, no uploads, and it works offline.

What it does:
• Scans with automatic edge detection and straightening
• Batch scans many pages into one PDF
• Copies text from scans, including Hindi, Marathi, Chinese, Japanese and Korean
• Signs, fills and annotates PDFs (Pro)
• Optional Google Drive backup, off by default

Free to use. Pro is a one-time US$9.99 purchase, with no subscription.

Get it on Google Play: https://play.google.com/store/apps/details?id=com.craftingapps.scannera
Website: https://scannera.in/?utm_source=youtube&utm_medium=video&utm_campaign=tour
Guides: https://scannera.in/blog/?utm_source=youtube&utm_medium=video&utm_campaign=tour

```
**Tags:** document scanner, pdf scanner android, offline scanner, scanner app without ads, camscanner alternative, scan to pdf, ocr app, hindi ocr, scannera

**Thumbnail:** `out/youtube-thumbnail-1280x720.png`. **Category:** Science & Technology. **Audience:** Not made for kids.

## Shorts
| File | Title | Link in description | Post on |
|---|---|---|---|
| short-1-photo-to-pdf.mp4 | Photo to PDF on Android, no app needed #shorts | /blog/convert-photos-to-pdf-android/ | now |
| short-2-scanner-uploads.mp4 | Is your scanner app uploading your ID? #shorts | /blog/do-scanner-apps-upload-documents/ | 3–4 days later |
| short-3-sharp-scan-tips.mp4 | 5 tips for a sharp phone scan #shorts | /blog/scan-documents-android-phone/ | 3–4 days later |

Add to the description: `Full guide: https://scannera.in<link>?utm_source=youtube&utm_medium=shorts&utm_campaign=blog`. Links in Shorts descriptions aren't clickable, so also **pin a comment** with the link and link the Short to the main video (the "Related video" field).

## Shorts format v2 (from the first Shorts' analytics)
"5 tips for a sharp scan" got 446 views in 2 days (88% from the Shorts feed, 11% from search), but
95.9% of viewers swiped away and most of the rest left at 0:04. Its first frame was an empty dark
screen: the logo and headline faded in over the first second. `shorts_v2.py` builds Shorts with:
- the hook fully on screen at frame 0 (no fade, no logo intro), shown as a before/after picture
- about 2 s per step, hard cuts, under 20 s in total; the brand appears only on the last screen
- an ending that leads back into the opening, so the Short loops
- text kept inside y 200–1450 and x < 960, clear of the Shorts buttons and title

Build: `python3 shorts_v2.py`, render with `render.js`, then `mix.py <name>` and `mux.sh` (as above).
Voice only for one video: `ONLY=<name> python tts.py <model.onnx> <voices.bin> af_heart 1.1`.

| File | Title | Link in description | Post on |
|---|---|---|---|
| short-3-sharp-scan-tips-v2.mp4 | Blurry phone scans? 5 quick fixes #shorts | /blog/scan-documents-android-phone/ | now |

Tags: `blurry scan fix, how to scan documents with phone, scanning tips, clear document scan, sharp scan tips, scan documents android, phone scanner tips, scan without scanner, study hacks, scannera`.
Hashtags at the end of the description: `#shorts #scanner #studytips`.
Goal: "Stayed to watch" above 50% (v1: 4.1%). Compare after 48 hours.

### All-in-one Short (`allinone.py` → `short-all-in-one.mp4`, 28 s)
Six separate scanner apps merge into Scannera, then each of the seven tools gets about 2 s with its own
effect. QR generator, custom watermark and signing carry a PRO badge, and the end card says so.
The QR code in scene 5 is real and opens scannera.in. Same file works as an Instagram Reel.

**Title:** Stop using 6 apps to scan 🤯 One app does it all #shorts

Tags: `all in one scanner app, document scanner, qr code scanner, barcode scanner, qr code generator, add watermark to pdf, ocr app, copy text from image, sign pdf on phone, pdf scanner android, scanner app, scannera`.

### Scan from your phone camera (`scan_camera.py` → `short-scan-from-camera.mp4`, 27 s)
Targets the searches "how to scan documents from mobile camera" and "how to scan on android phone".
A plain photo of a page on a table, crossed out, then 3 steps (edges lock on, page straightens,
filter wipe), one PDF, on-device, photo vs. scan, Google Play end card. Free features only.

**Title:** How to scan documents from mobile camera 📸 (3 steps) #shorts

Tags: `how to scan documents from mobile camera, how to scan on android phone, scan documents with phone, mobile scanner, document scanner app, scan to pdf, phone camera scanner, scan without scanner, android tips, scannera`.

### Phone as a barcode scanner (`barcode_short.py` → `short-barcode-scanner.mp4`, 22 s)
Targets "bluetooth barcode scanner for mobile" and "how to make barcode scanner at home". Claims only
what the app does: reads standard barcodes and QR codes on the device; open, copy or share the result;
history; offline. No price lookup or checkout/inventory claims. Free code scans are limited (end card
says "Pro for unlimited scans"). New Shorts share `shortkit.py` (base CSS, timing, end card).

**Title:** Don't buy a barcode scanner: use your phone 📱 #shorts

Tags: `barcode scanner for mobile, bluetooth barcode scanner for mobile, how to make barcode scanner at home, phone barcode scanner, barcode scanner app, qr code scanner, scan barcode with phone, android barcode scanner, scannera`.

### QR code with your details (`qr_details.py` → `short-qr-details.mp4`, 19 s)
Targets "how to create qr code for personal details". The generator makes codes for links and text
(Pro), so details go in as text; no contact-card claim. Placeholder details only; the QR codes in the
video are real and decode to that text.

**Title:** How to create a QR code for your personal details 📇 #shorts

Tags: `how to create qr code for personal details, qr code generator, make qr code on phone, qr code for business card, qr code for contact details, text to qr code, link to qr code, qr code maker android, scannera`.

### Brand Short, YouTube + Instagram (`brand_short.py` → `short-brand.mp4`, 21 s)
Hook at frame 0: "This scanner app has NO subscription / NO account / NO internet needed" stamps, then
scan → clean, copy text (Hindi too), QR generator (real screen), sign PDFs (Pro), "Pay once. Keep it.",
end card. Same file for Shorts and Reels; cover `out/short-brand-cover.jpg`.

**Title:** This scanner app has NO subscription 🤯 #shorts

Tags: `scanner app, document scanner, pdf scanner app, no subscription scanner, offline scanner app, scan documents with phone, hindi ocr, qr code generator, sign pdf on phone, camscanner alternative, scannera`.

### Long video: 10 phone scanning tricks (`tricks_video.py` → `video-10-scan-tricks.mp4`, 1:48, 16:9)
Listicle for search ("how to scan documents with phone", "scanning tips"). Hook with before/after, a
TRICK n/10 counter, outro with room on the right for end-screen elements (last 15 s).
Thumbnail: `out/video-10-scan-tricks-thumbnail.jpg` (from `thumb-10-tricks.html`).

**Title:** You're Scanning Documents WRONG — 10 Phone Scanning Tricks

Chapters: 0:00 Intro · 0:09 Daylight, not flash · 0:18 Dark surface · 0:26 Any angle · 0:32 Filters ·
0:41 One PDF · 0:51 Copy the text · 1:01 Search inside scans · 1:09 Card modes · 1:15 Sign without
printing · 1:24 Keep it private · 1:33 Which trick was new?

### Cyber café Short (`cafe_short.py` → `short-cyber-cafe.mp4`, 24 s)
"Don't buy X" money-saving pattern (the channel's #2 Short). Café board says "₹ / page" (no price
stated). Real crop, pages and share screens; generic share sheet with no brand logos.

**Title:** Stop paying the cyber café to scan documents 📄 #shorts

Tags: `how to scan documents on phone, scan documents without cyber cafe, scan and send pdf on whatsapp, make pdf on phone, scan multiple pages into one pdf, document scanner app, cyber cafe, scannera`.

### "If found, scan me" Short (`found_short.py` → `short-if-found.mp4`, 26 s)
QR tag with "If found, please call" for bags, keys, school bags, pet collars. Made offline with the QR
generator (Pro). Every QR on screen decodes to the dummy text. Screens: `found_screens.py` swaps the
dummy text into the real generator and Scan result screens.

**Title:** Put this QR on your bag 🎒 (if you ever lose it) #shorts

Tags: `qr code for lost items, if found qr code, luggage tag qr code, qr code for keys, pet tag qr code, school bag qr code, make qr code offline, qr code generator app, scannera`.

### Airplane mode test Short (`airplane_short.py` → `short-airplane-test.mp4`, 28 s)
Step 1 airplane mode on (drawn quick settings), step 2 real generator makes the code, step 3 a friend
scans it: TEST PASSED. Then online QR makers vs on-phone, uses, never expires. QRs decode to the text
on the real screens.

**Title:** I made a QR code in AIRPLANE MODE ✈️ (test) #shorts

Tags: `qr code generator offline, make qr code without internet, offline qr code generator app, qr code for phone number, wifi password qr code, airplane mode test, private qr code generator, qr code maker android, scannera`.

### QR chat Short (`qrchat_short.py` → `short-qr-chat.mp4`, 26 s)
"No internet? We texted with QR codes 😂": two phones in airplane mode trade messages as QR codes,
showing the offline scanner and generator. Screens from `chat_screens.py`; the codes decode.

**Title:** No internet? We texted with QR codes 😂✈️ #shorts

Tags: `offline qr code scanner, offline qr code generator, qr code without internet, qr scanner app, qr code maker android, airplane mode, qr code message, text to qr code, scannera`.

## Channel setup (once)
1. Banner: `out/channel-banner-2560x1440.png` (the text sits inside the 1546×423 area that shows on phones)
2. Profile picture: `docs/assets/icon.png`
3. Links: Website (scannera.in), Google Play
4. Feature the main video as the channel trailer

## Next Shorts (one per article)
- Copy text from a photo (after 10 Dec): Lens, Keep, then Hindi OCR in Scannera
- Sign a PDF (after 13 Dec): free ways vs DSC / Aadhaar eSign
- Multiple pages in one PDF
- Microsoft Lens has retired: what to use now
