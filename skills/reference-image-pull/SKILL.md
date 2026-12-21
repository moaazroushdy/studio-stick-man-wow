---
name: reference-image-pull
description: Pull a reference image at the highest resolution the source actually holds - the largest file on the CDN, not the copy the page happens to show - and record who owns it. Covers YouTube thumbnails and channel art, Pinterest originals, TikTok covers, Instagram through the owner's signed-in browser, Behance, and any page's largest srcset entry, plus the screenshot route when no file can be fetched. Load before a reference board or a thumbnail is built, and whenever a reference looks soft.
---

# Reference image pull

A page shows you a resized copy. The upload is usually still on the CDN behind
it, at two to sixteen times the pixels. Every number below was measured on
2026-12-21; `TEST-REPORT.md` beside this file holds the raw runs.

| what a page save gives | what the CDN still has | gain |
| --- | --- | --- |
| YouTube thumbnail from the feed, 480x360 | `maxresdefault.jpg`, 1280x720 | 5.3x pixels |
| YouTube channel avatar, 68x68 | `=s0`, 1547x1547 | 517x pixels |
| Pinterest pin page, 736x552 | `/originals/`, 1280x960 | 3x pixels |
| TikTok cover in the embed, 540x960 | `cover`, 1080x1920 | 4x pixels |
| Instagram grid tile, ~300px | post file in the signed-in DOM, 1215x2160 | ~29x pixels |
| BBC article image, 480x269 srcset entry | `images/ic/raw/`, 1920x1080 | 16x pixels |

## 1. The order of attempts

Work down this list. Stop at the first step that returns a real file.

1. **The file at the largest size the CDN keeps.** Rewrite the URL, do not
   scrape. `pull.py` knows the shapes in §2.
2. **The page's own metadata**, in this order: `og:image`, `twitter:image`,
   `link rel=image_src`, JSON-LD `image`/`contentUrl`, then the `srcset`
   entries sorted by their `w` descriptor. The largest `srcset` entry is the
   page telling you where the big file is.
3. **A real browser reads the DOM.** Some pages build the image in JavaScript
   and hand a plain fetch an empty shell or a 403. `shot.mjs` opens the page in
   Chrome, lets it run, and prints every image URL with its natural size.
4. **The owner's signed-in session.** Instagram, X, Dribbble and Behance pages
   answer 403 to a server. The cloud browser, signed in as the owner, sees the
   image; the URL it holds is fetchable from inside that session only.
5. **A screenshot**, at the source's own resolution, only when 1-4 gave no file.

## 2. The platform shapes

Exact URL shapes. Each was fetched and measured today; a shape that fails gets
the next one.

**YouTube thumbnail** - `https://i.ytimg.com/vi/<ID>/maxresdefault.jpg`
Try in this order, stop at the first that measures above 120x90 (a missing size
answers 200 with a 120x90 grey placeholder, which is how a naive script ships a
blank):
`maxresdefault.jpg` → `maxres2.jpg` → `hq720.jpg` → `sddefault.jpg` (640x480) →
`hqdefault.jpg` (480x360, what the feed shows) → `mqdefault.jpg`.
`maxresdefault.webp` answers 404 today; do not rely on it.
The ID comes from `watch?v=`, `/shorts/`, `/embed/`, `/live/` or `youtu.be/`.

**YouTube channel art** - the URL carries its size in the query. Drop it.
`...=s68-c-k-c0x00ffffff-no-rj` → `...=s0` (1547x1547 measured).
Banner: `...=w1707-fcrop64=1,...` → `...=w2560-fcrop64=1,...` (2048x339).
Both live in the channel page HTML under `yt3.googleusercontent.com`.

**Pinterest** - swap the width bucket for `originals`, first segment only:
`https://i.pinimg.com/736x/ab/cd/ef/<hash>.jpg` →
`https://i.pinimg.com/originals/ab/cd/ef/<hash>.jpg`.
The upload keeps its own type, so a 403 on `.jpg` means try `.png`, then
`.webp`. Take the pin's own `og:image` as the starting point - a pin page also
carries related pins, and scanning every `pinimg` URL hands you someone else's
image with this pin's provenance attached.

**TikTok cover** - `cover` and `originCover` sit in the page's
`__UNIVERSAL_DATA_FOR_REHYDRATION__` JSON. `cover` measured 1080x1920,
`originCover` 540x960. Both are signed and expire; fetch immediately.
The oEmbed thumbnail is smaller still and is not worth a request.

**Instagram** - the signed-in profile page's `<img>` elements already point at
full-size post files (`scontent-*.cdninstagram.com`, measured 1215x2160 and
1080x1920). Fetch that URL **from inside the same browser session**: it answers
403 to a server IP, and stripping the `stp=` transform parameter to "get the
original" also answers 403 - that old trick is dead. §4 has the transfer.

**Behance** - the page answers 403 to a plain fetch and a "Client Challenge" to
headless Chrome. The signed-in cloud browser loads it; its `<img>` URLs are
`mir-s3-cdn-cf.behance.net/project_modules/disp/<hash>.<ext>`, and
`project_modules/source/` serves the same file.

**Any other page** - `pull.py grab` reads `og:image`, `srcset` (largest first),
JSON-LD, `<img>`, and CSS `background-image`, then measures every candidate and
keeps the biggest real one.

**Video frames** - a frame from the film itself beats every thumbnail: a 1080p
Short is 1080x1920 against the thumbnail's 1280x720 crop.
`python3 skills/reference-image-pull/pull.py frame <url> --at 2.5`
needs `yt-dlp` and `ffmpeg`. From a server IP YouTube answers "Sign in to
confirm you're not a bot" and TikTok answers 403 on the mp4 (both measured
today); run it with the owner's cookies (`--cookies-from-browser chrome`) or on
the owner's machine. Without that, the ceiling is the largest thumbnail.

## 3. Verify the file, do not trust the URL

Three checks, every time. `pull.py` does all three and writes them into the
sidecar.

1. **Measure the bytes.** `PIL.Image.open(...).size`, never the URL, never the
   `<img>` tag's `width` attribute. A file named `maxresdefault` can be 120x90.
2. **Reject the placeholder sizes.** 120x90 on YouTube. A file under
   `--min-px` is refused, not saved.
3. **Compare the gain.** If the "original" is not bigger than the copy the page
   served, say so and keep the bigger one. Sometimes the upload is small - one
   measured Pinterest pin's original was 640x612 against a 736x552 page copy,
   and the honest answer is "that is the best that exists".

An upscaler is not a fix. It invents detail. If the source is small, the
reference is small, and the skill says so rather than shipping a 4x lie.

## 4. When the file only exists inside a session

Instagram, X, Dribbble and Behance give a server a 403. The cloud browser,
signed in as the owner, can read the DOM and fetch the bytes:

```js
// cloud_browser execute-js, on the page the owner is allowed to see
const imgs = [...document.querySelectorAll("img")]
  .map(i => ({src: i.currentSrc || i.src, w: i.naturalWidth, h: i.naturalHeight}))
  .filter(x => x.w > 500).sort((a, b) => b.w * b.h - a.w * a.h);
const top = imgs[0];
const r = await fetch(top.src);
const buf = new Uint8Array(await r.arrayBuffer());
let s = ""; const CH = 0x8000;
for (let i = 0; i < buf.length; i += CH) s += String.fromCharCode.apply(null, buf.subarray(i, i + CH));
return {w: top.w, h: top.h, bytes: buf.length, b64: btoa(s)};
```

Pipe `b64` straight to a file, never through the chat:

```bash
tools cloud_browser execute-js --lease-id <id> --tab-id <n> --script "$(cat pull.js)" --json \
  | jq -r '.structured.b64' | base64 -d > ref/pulls/<name>.jpg
```

That returns the exact bytes (measured: a 345,808-byte Instagram file at
1215x2160, byte-for-byte). Reading an image is a read; never use this to call a
site's write endpoints, and never script a loop of requests against a signed-in
account.

## 5. The screenshot route

When there is no file - a canvas, a CSS-only composition, a player frame, a
page that blocks downloads - shoot it, and shoot it at the source's own size.

```bash
cd skills/reference-image-pull && npm i puppeteer-core    # once; node_modules is git-ignored
node skills/reference-image-pull/shot.mjs "<page url>" --out ref/pulls --selector "img.hero"
```

The rule that keeps a screenshot honest: `deviceScaleFactor = naturalWidth /
clientWidth`, clamped to 1-4. The PNG then holds the image's own pixels. A
screenshot can never beat the file the browser actually loaded: a 400px preview
shot at 4x is a 1600px blur. If `shot.mjs` reports `upscaled: true`, the answer
is the file, not a bigger screenshot.

`shot.mjs` prints every candidate with its natural size first, so most of the
time the screenshot is not the output - the URL list is, and §1 step 1 finishes
the job.

## 6. Provenance and rights

Every pull writes `<name>.json` beside the image and appends one line to
`SOURCES.md`: file, pixels, creator, page URL, date. The sidecar carries the
page, the image URL, the measured size, the sha256 and the rights line.

The work is published under Moaz's name, so:

- The reference is **internal**. Rebuild the idea in our own art; never ship
  someone else's file inside a published thumbnail, film or post.
- Credit the creator in the sidecar and in `SOURCES.md`, always, even when the
  image is only used for a moodboard.
- A reference board that goes to a client carries the source list with it.

## 7. Forbidden

- Paywalls, logins that are not the owner's, and private accounts.
- Any other person's account or cookies, ever. The only session this skill uses
  is Moaz's own, in the cloud browser.
- Stripping watermarks to republish, and re-uploading a creator's image as our
  own.
- Bulk scraping a signed-in feed. One page, the images the task needs, then
  stop. Automated traffic gets the owner's account flagged.
- Presenting an upscaled file as a high-resolution pull. If the only copy is
  small, that is the finding.

## 8. Where these rules come from

- **Measured here, 2026-12-21.** Every number in the table and in §8 is a
  `PIL` measurement of bytes that arrived, on the targets listed in
  `TEST-REPORT.md`. Nothing is quoted from a blog.
- **Pinterest's size buckets and the extension trap.** Two independent write-ups
  that measured it themselves: `raptordownloader.com/articles/pinterest-image-original-size/`
  (30 pins, 2026-11-10) and `getfeedcleaner.com/blog/download-pinterest-images-full-size`.
  Their figure for pin `441282463481903715` - 1,280x960 PNG, 750,892 bytes - is
  byte-identical to what `pull.py` returned today, which is why the `.png` retry
  after a 403 is a rule and not a guess.
- **YouTube's size names** are read off YouTube's own image CDN: the same ID
  answers `maxresdefault`, `hq720`, `sddefault`, `hqdefault` and `mqdefault` at
  the sizes in §2, and a size that does not exist answers 200 with a 120x90
  placeholder.
- **The deviceScaleFactor rule** is the Chrome DevTools protocol's own: the
  screenshot is rendered at `deviceScaleFactor` device pixels per CSS pixel, so
  matching it to `naturalWidth / clientWidth` is what makes the PNG equal the
  image instead of the layout.
- **The signed-in transfer** is measured: from `instagram.com` the in-page
  `fetch` of an `scontent` file returns 200 and the exact bytes; from
  `behance.net` the same call fails with "Failed to fetch" (CORS), so on Behance
  the URL is what you take, not the bytes.


## 9. Known limits, measured 2026-12-21

| route | result from a server IP |
| --- | --- |
| `i.ytimg.com` thumbnails, `yt3` channel art | works |
| `i.pinimg.com` originals | works |
| TikTok cover JSON | works |
| `scontent.cdninstagram.com` | 403 (needs the session) |
| Instagram embed / oEmbed | login wall |
| Behance page (curl and headless Chrome) | 403 / Client Challenge |
| Dribbble, Unsplash page HTML | 202 / 401 |
| YouTube video download (yt-dlp, any player client) | bot check |
| TikTok mp4 (page `playAddr`, yt-dlp) | 403 |

The pattern: **image CDNs are open, video and social pages are not.** So a
server can pull stills but not frames, and the browser session covers the rest.
