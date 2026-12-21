# TEST-REPORT - reference-image-pull, measured 2026-12-21

Ten real targets, all from large creators in the studio's lane (business, sales,
motivation, stickman). Each one was pulled twice:

- **naive** = what you get by opening the page and saving the image the page
  shows: the `og:image` the page points at, or the thumbnail in the feed/grid.
- **pull** = what `pull.py grab` returned.

Every number is `PIL.Image.open(...).size` on the bytes that arrived. Nothing
here is read from a URL or from an `<img>` tag.

| # | target | naive | pull | gain | route |
| --- | --- | --- | --- | --- | --- |
| 1 | Alex Hormozi, long-form (`D_Np8NOkkXA`) | 480x360 | **1280x720**, 260 KB | 5.3x px | `maxresdefault.jpg` |
| 2 | Iman Gadzhi (`VspUM190O78`) | 480x360 | **1280x720**, 224 KB | 5.3x px | `maxresdefault.jpg` |
| 3 | Ali Abdaal (`GjAMvuopeD8`) | 480x360 | **1280x720**, 321 KB | 5.3x px | `maxresdefault.jpg` |
| 4 | MrBeast (`hUYP14z7zOQ`) | 480x360 | **1280x720**, 343 KB | 5.3x px | `maxresdefault.jpg` |
| 5 | stickman Short (`bdn3y1UZ_BU`) | 480x360 | **1280x720**, 178 KB | 5.3x px | `maxresdefault.jpg` |
| 6 | TikTok @ahormozi (`7684509361129000206`) | 540x960 (`originCover`) | **1080x1920**, 72 KB | 4x px | page JSON `cover` |
| 7 | Pinterest pin `441282463481903715` | 736x552, 27 KB | **1280x960**, 750 KB PNG | 3x px | `/originals/` |
| 8 | Instagram @garyvee post | no server route (embed = login wall) | **1215x2160**, 345 KB | - | signed-in browser session |
| 9 | YouTube channel avatar (@AlexHormozi) | 68x68, 3 KB | **1547x1547**, 2.5 MB | 517x px | `=s0` |
| 10 | BBC News article image | 480x269, 13 KB | **1920x1080**, 20 KB | 16x px | `images/ic/raw/` |

Two extra rows, measured but not in the table above because they show the
positive: the YouTube channel banner went 1707x282 → 2048x339 (`=w1707` →
`=w2560`). And one honest negative: on a second Pinterest pin the original came
back at 640x612 against a 736x552 page copy - the upload itself is small, and
the right answer is to keep the bigger file and write down that no larger copy
exists.

## What the naive column really is

For YouTube, the page's `og:image` is the same `maxresdefault.jpg`, so a script
that reads `og:image` does as well as this skill. The naive loss is the human
route: right-click the thumbnail in the feed, or save it from a search result.
That file is `hqdefault.jpg` at 480x360, and it is what every screenshot-and-save
flow produces. From a server IP the watch page itself came back without any
`og:image` at all, which is why the table's naive column is the feed thumbnail.

For Instagram the naive route is not a smaller file, it is **no file**: the
public embed answered a login wall, `scontent` answered 403 to the server, and
stripping the `stp=` transform parameter (the advice most blog posts still give)
answered 403 as well. The 1215x2160 file only exists inside the owner's
signed-in session.

## Commands used

```bash
python3 skills/reference-image-pull/pull.py grab "https://www.youtube.com/watch?v=D_Np8NOkkXA" --out ref/pulls
python3 skills/reference-image-pull/pull.py grab "https://www.tiktok.com/@ahormozi/video/7684509361129000206" --out ref/pulls
python3 skills/reference-image-pull/pull.py grab "https://www.pinterest.com/pin/441282463481903715/" --out ref/pulls
python3 skills/reference-image-pull/pull.py probe "https://yt3.googleusercontent.com/<hash>=s68..." "https://yt3.googleusercontent.com/<hash>=s0"
```

Instagram, in the cloud browser signed in as the owner:

```js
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

piped to `jq -r '.structured.b64' | base64 -d > ref/pulls/<name>.jpg`. The file
arrived at exactly 345,808 bytes, 1215x2160 - the bytes the CDN served, not a
re-encode.

## Failures, and what they cost

| attempt | result | consequence |
| --- | --- | --- |
| `yt-dlp` on a YouTube Short, default client | "Sign in to confirm you're not a bot" | no frame from a server IP |
| `yt-dlp` with `player_client=tv_simply`, `android_vr` | same bot check | the client name is not the fix |
| `yt-dlp` on the TikTok mp4 | "Unexpected response from webpage request" | no frame |
| `curl` the TikTok `playAddr` mp4 with referer | 403 | no frame |
| `curl` the Instagram CDN URL | 403 | needs the session |
| `curl` the Instagram embed | login wall | needs the session |
| headless Chrome on Behance | "Client Challenge" | needs the session |
| `curl` Dribbble / Unsplash | 202 / 401 | needs the session |
| YouTube `maxresdefault.webp` | 404 | do not rely on the webp copy |

One thing this test caught, and it is the reason the extension retry exists: the
pin's original answered **403** for `.jpg`, three times, and only the `.png` copy
returned the file. A script that trusts the 403 ships the 736-pixel page copy and
never knows. The file that came back - 1,280x960 PNG, 750,892 bytes - matches to
the byte what an independent measurement of the same pin published on
2026-11-10, which is the check that this is the real upload and not a resize.

A second bug the run found: an early Pinterest pull returned a 640x612 image
with this pin's provenance attached, because the adapter scanned every `pinimg`
URL on the page (a pin page carries related pins too) and took the biggest. It
now starts from the pin's own `og:image`. A wrong image carrying the right
credit is the worst kind of quiet error.

## What this means for the studio

- Every YouTube reference in the repo can be 1280x720 today, for free, from the
  server. Anything at 480x360 in a reference board is a choice, not a limit.
- A 1080x1920 film reference needs a frame, not a thumbnail: the thumbnail of a
  Short is a 1280x720 landscape crop of a vertical film. Frames need the
  owner's cookies; without them the ceiling is 1280x720.
- Instagram, X, Dribbble and Behance references go through the signed-in
  browser session. That is one extra step, not a wall.
- The rights line matters: these are references. The published thumbnail is
  built from them, never cut out of them.
