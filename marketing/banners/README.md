# Blog share banners

One HTML file per post, each designed around its topic rather than a shared
template. Each renders to a 1200×630 JPEG at `docs/assets/blog/<slug>.jpg`,
the image used for Open Graph, X and the post's JSON-LD.

To re-render one or more banners (uses the preinstalled Playwright Chromium):

```bash
node marketing/banners/render.js scan-multiple-pages-one-pdf
```

For a new post, copy the banner closest in spirit, change the hook and the
illustration to fit the topic, and keep the Scannera mark and
`scannera.in/blog` in the corners. Short hook, not the full title: the
social card already shows the title underneath.
