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
| short-4-copy-text-from-photo.mp4 | How to Copy Text from Photo in Android (Even Hindi) #shorts | /blog/copy-text-from-photo-android/ | Mon 14 Dec |
| short-5-sign-pdf-android.mp4 | How to Sign PDF on Android Phone for Free #shorts | /blog/sign-pdf-android/ | Wed 16 Dec |
| short-6-scan-multiple-pages-pdf.mp4 | How to Scan Multiple Pages into One PDF in Mobile #shorts | /blog/scan-multiple-pages-one-pdf/ | Fri 18 Dec |
| short-7-camscanner-alternative.mp4 | CamScanner Alternative App Without Ads (4 Free Picks) #shorts | /blog/camscanner-alternatives-android/ | Sun 20 Dec |

Add to the description: `Full guide: https://scannera.in<link>?utm_source=youtube&utm_medium=shorts&utm_campaign=blog`. Links in Shorts descriptions aren't clickable, so also **pin a comment** with the link and link the Short to the main video (the "Related video" field).

## Channel setup (once)
1. Banner: `out/channel-banner-2560x1440.png` (the text sits inside the 1546×423 area that shows on phones)
2. Profile picture: `docs/assets/icon.png`
3. Links: Website (scannera.in), Google Play
4. Feature the main video as the channel trailer

### Short 8: messy paper to clean scan (made to get downloads)
`short-8-messy-paper.mp4`, 25 s, no voice: sound effects and a beat, with big on-screen text, so it works muted. A made-up, creased rent receipt on a dim table → edges found → flat, clean page (straightened, shadow removed, Auto Enhance) → before/after wipe → text recognised, including a Hindi line → copied into a chat → offline, nothing uploaded, no account → "Free on Google Play". Shows only features listed on scannera.in, with a small "Illustration" note on the before/after. Sources: `video/messy/` (receipt.html → shoot.js → messy.py → gen.py → render.js → mix8.py).
- **Title:** Best Scanner App for Android? Watch This Messy Paper #shorts (alt: How to Scan Documents on Android: Messy Paper to Clean PDF #shorts)
- **Description:** A creased, shadowy paper becomes a clean, straight scan, then the text (even Hindi) is copied out, all on the phone, offline, with no account. Scannera is free on Google Play. #documentscanner #android #pdf

### Short 9: airplane mode challenge (made to get downloads)
`short-9-airplane-qr.mp4`, 30 s, with a voice-over (Kokoro af_heart, the channel voice) and big captions, so it also works muted. Voice script: `video/airplane/narration.json` (start time + line); `tts9.py` speaks it, `mix9.py` ducks the music under it, and `out/short-9-airplane-qr.srt` is the captions file for upload. An open challenge in three rounds, all with no internet: **1. online QR generator** (the site can't load: no internet, no QR), **2. the phone's camera** (reads QR codes, has no way to make one), **3. Scannera** (real screen recordings: it makes the code, and a second offline phone reads it). Then a scoreboard (✕ ✕ ✓) and the challenge: "Airplane mode on. Can *your* app do it? Comment ✈ if it worked." Rounds 1–2 are illustrations (generic site, no brand, labelled). We don't claim other apps can't do it, only what's true of websites and camera apps. Sources: `video/airplane/` (overlay.html → render-alpha.js, mix9.py, assemble.sh). Draft with placeholders: `video/airplane/out/short-9-draft.mp4`.

**Before recording (both phones):** clear notifications, turn on Do Not Disturb, set the battery saver off so the screen recorder doesn't stutter, and use Android's own screen recorder (it works offline). Turn airplane mode on *on camera*, and check that Wi-Fi and Bluetooth also show as off.

**Clip A, phone 1 (keep it quick, about 10–15 s):**
1. Start on the home screen. Swipe down Quick Settings, tap **Airplane mode**, and pause 1 s so the plane icon shows in the status bar.
2. Open Scannera → QR code generator.
3. Type a short message, for example: `Chai at 5? Bring the notes. 9876500000` (a made-up number).
4. Create the QR and hold on it for 2 s.

**Clip B, phone 2 (about 5–7 s):** airplane mode already on and visible in the status bar → Scannera → Scan QR → point at phone 1's code → hold on the result for 2 s.

**Build:** `<kokoro venv>/bin/python tts9.py kokoro-q8.onnx voices.npz af_heart 1.1`, then `./assemble.sh clipA.mp4 A_IN A_OUT clipB.mp4 B_IN B_OUT` (seconds in each recording). Clip A fills 8.4–18 s and clip B fills 18–23 s; longer parts are sped up to fit, so keep each under about 2x.

- **Title:** Airplane Mode Challenge: Can Your Phone Make a QR Code? #shorts (alt: QR code kaise banaye bina internet ke #shorts)
- **Description:** Open challenge: Wi-Fi off, mobile data off, airplane mode on. Can your phone make a QR code? Online generators need internet and camera apps only read codes. Scannera makes a QR code from any text or link on your phone, and another offline phone reads it. Try it and comment ✈ if your app passed. Nothing uploaded, no account. Scannera is free on Google Play. #qrcode #android #airplanemode
- **Pinned comment:** Get Scannera: https://play.google.com/store/apps/details?id=com.craftingapps.scannera
- **Don't say:** "100% secure". Anyone who sees a QR code can read it, so don't put passwords in codes you post.

### Searchable titles (Shorts 4–7)
Titles start with the exact words people type into YouTube search (checked with YouTube autocomplete, India): "how to copy text from photo in android", "how to sign pdf on android phone", "how to scan multiple pages into one pdf in mobile", "camscanner alternative app". The hook is on screen from the first frame, so the Shorts feed thumbnail is never blank.

Descriptions (add the UTM link line above, then 3 hashtags):
- **Short 4:** Copy text from any photo on Android in 4 taps with Google Lens: open the photo in Google Photos, tap Lens, select the words, tap Copy. Works for Hindi and Marathi too. For private documents like ID cards or bank letters, Scannera reads the text on your phone without uploading it. #android #googlelens #hindi
- **Short 5:** Sign a PDF on your Android phone for free with Adobe Acrobat Reader's Fill & Sign: draw your signature, place it, save. Fine for everyday forms; some official portals need a DSC or Aadhaar eSign instead. #pdf #android #esign
- **Short 6:** Scan many pages into one PDF with the free Google Drive scanner: start a scan, capture page 1, tap + for each next page, save as PDF. #pdf #android #scanner
- **Short 7:** 4 free CamScanner alternatives without ads: Files by Google, Google Drive's scanner, Genius Scan (no watermark on the free plan) and FairScan (open source). Full comparison on our blog. #camscanner #scanner #android

Tags (all four): document scanner, android tips, pdf, scannera, plus the title's search phrase.

## Next Shorts (one per article)
- Microsoft Lens has retired: what to use now
- Keep Aadhaar, PAN and passport copies safe (with article 9)
