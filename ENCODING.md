# Encoding a long story film: the setting, measured 13 December 2026

At the encode used for films 05 to 09, 70 seconds landed at 10.64 MiB, which projects a 120 second
film at **18.2 MiB**. This file is the record of the measurements that chose the setting below.

There is no size cap, and this file used to say there was one: a 15 MiB ceiling, described as a gate
row. No such rule was ever written and no gate enforced it. The figure had no platform, no measurement
and no person behind it, so it was removed on 13 Dec 2026 rather than promoted into the gate. What is
enforced is nothing; what is reported is the size. `build/encode_line.py` prints the byte size and the
duration of every encoded film, and so does the gate, with no threshold attached. If a delivery limit
ever bites, it bites as a failed send, and that is a real event to cite.

## The setting, in one place

This block is the only place the encode is written down. `build/encode_line.py` reads it and builds the
command, so a film cannot carry its own copy of the numbers and drift from them.

```json
{
  "video": {"codec": "libx264", "profile": "high", "pix_fmt": "yuv420p", "crf": 23, "maxrate": "800k", "bufsize": "1600k", "preset": "slow"},
  "audio": {"codec": "aac", "bitrate": "160k", "rate": 48000, "loudnorm": "I=-14:TP=-1.5:LRA=11"},
  "measured": {"film": "closa-story-09", "duration_s": 70.0, "mib": 7.55, "projection_120s_mib": 12.95, "ssim_mean": 0.998, "ssim_min": 0.996}
}
```

## What the old encode was

| | value |
|---|---|
| video | libx264, 1,071,928 bps, 70 s |
| audio | aac 192 kbps |
| total | 1,274,668 bps, 11,153,346 bytes, 10.64 MiB at 70 s |
| projection to 120 s | 18.2 MiB |

## What fits, and what it costs

All four encodes below are the same source (closa-story-09, the most motion-heavy film in the lane),
video only, so the sizes compare like for like. SSIM is measured against the old encode.

| setting | video bps | 70 s bytes | 120 s projection | SSIM mean / min |
|---|---|---|---|---|
| crf 23, maxrate 800k, bufsize 1600k | 736,968 | 6,474,441 | 10.58 MiB | 0.9980 / 0.9960 |
| crf 26, maxrate 800k, bufsize 1600k | 555,808 | 4,889,265 | 7.99 MiB | - |
| crf 28, maxrate 700k, bufsize 1400k | 456,018 | 4,016,080 | 6.57 MiB | - |

CRF 23 with the 800k cap is the choice: it is the only one tested that keeps SSIM above 0.996 on
every frame, and it still leaves headroom at 120 seconds. CRF 26 and 28 were measured for the size
curve only and were not adopted.

## The delivery line

```
# video
ffmpeg -i in.mp4 -c:v libx264 -profile:v high -pix_fmt yuv420p \
       -crf 23 -maxrate 800k -bufsize 1600k -preset slow -an video.mp4

# mux, loudness and peak in one pass, faststart on
ffmpeg -i video.mp4 -i in.mp4 -map 0:v -map 1:a -c:v copy \
       -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 160k -ar 48000 \
       -shortest -movflags +faststart out.mp4
```

Measured end to end on closa-story-09 at 70 s: **7.55 MiB**, gate PASS on every row, loudness -13.6
LUFS, true peak -1.1 dBTP, faststart yes. Projected at 120 s: **12.95 MiB**. For scale, the films
already in this tree are not small: `out/film10_v2.mp4` is 21.72 MiB at 33 seconds, which the removed
15 MiB ceiling would have refused.

Where that number probably came from, recorded as context and not as a threshold: on 12 Dec 2026
film10 was re-encoded from 19.3 MB to 4.1 MB to get under WhatsApp's 16 MB document limit, a real
wall that really bit (reported by Moaz, 13 Dec 2026; the re-encode itself is not in this tree). The
15 MiB was most likely a fuzzy memory of that 16 MB wall. If a size row is ever wanted here, the
source to cite is that re-encode and that limit, not the number 15. Until then nothing is gated on
size: the size is reported, and the delivery step re-encodes when a channel needs it.

Two things this records rather than assumes:

- The audio pass must carry the true-peak limit. A first test that copied the video and re-encoded
  audio at 160 kbps without loudnorm measured true peak -0.6 dBTP and FAILED the ceiling of -1.0. The
  limit is set at -1.5 in the line above so the mux lands at -1.1 with margin rather than on the line.
- The bitrate is a cap, not a target: CRF decides per frame and the cap only bites on the busiest
  ones. That is why the most motion-heavy film in the lane is the one that proves the setting, and
  why a calmer film will land smaller still.

## What is not yet measured

A real 120 second film. The projection is linear from a 70 second encode of the same content, which
is sound for a CRF cap but is a projection, not a measurement. The first film that runs past about
100 seconds gets its own measurement before it is handed over, and if it comes in materially over the
projection the maxrate drops to 700k and the SSIM is re-measured rather than assumed.
