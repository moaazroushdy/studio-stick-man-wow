# Montage mounting recipe — L5 Qur'an stem (ffmpeg, tested 2026-12-21)

Mounts the Alafasy recitation as its own stem in the montage per
`../SKILL.md` §L5: L1/L2/L3 muted during the verse (+0.4s guards), L4
ambience ducked −14 dB, fades on the other stems only, verse waveform
untouched (`adelay` only), WAV stem delivery, two-pass loudnorm to
−14 LUFS / TP −1.5 dBTP. Companion law: `quran-and-hadith` (source,
checksum, exact text, credit, rights status).

## Inputs / parameters

- `L1.wav L2.wav L3.wav L4.wav` — full-film-length pre-mix stems, 48 kHz
  (silence where inactive). `verse.mp3` — verified Alafasy file for the
  ayah (never committed to a repo; ledger row + sha256 recorded).
- `DUR` film duration s · `VS` verse start s (first recited word) ·
  `VD` verse duration s (ffprobe) · `VE = VS + VD` · guard `G = 0.4`.
- Duck gain for −14 dB: `10^(-14/20) = 0.1995`.

## 1. Build stems + pre-loudnorm master (one command)

Mute-with-fades gain (L1/L2/L3; 120 ms out ending at `VS-G`, 150 ms in
starting at `VE+G`) and duck gain (L4; 0.5 s down to 0.1995, hold to `VE`,
0.8 s up) are `volume` expressions, `eval=frame`:

```bash
VS=12.0; VD=8.4; VE=$(python3 -c "print($VS+$VD)"); DUR=40; G=0.4
MUTE="volume='if(lt(t,$VS-$G-0.12),1,if(lt(t,$VS-$G),($VS-$G-t)/0.12,if(lt(t,$VE+$G),0,if(lt(t,$VE+$G+0.15),(t-$VE-$G)/0.15,1))))':eval=frame"
DUCK="volume='if(lt(t,$VS-0.5),1,if(lt(t,$VS),1-(1-0.1995)*(t-($VS-0.5))/0.5,if(lt(t,$VE),0.1995,if(lt(t,$VE+0.8),0.1995+(1-0.1995)*(t-$VE)/0.8,1))))':eval=frame"
VSMS=$(python3 -c "print(int($VS*1000))")

ffmpeg -i L1.wav -i L2.wav -i L3.wav -i L4.wav -i verse.mp3 -filter_complex "\
[0:a]aresample=48000,$MUTE,atrim=0:$DUR[s1];\
[1:a]aresample=48000,$MUTE,atrim=0:$DUR[s2];\
[2:a]aresample=48000,$MUTE,atrim=0:$DUR[s3];\
[3:a]aresample=48000,$DUCK,atrim=0:$DUR[s4];\
[4:a]aresample=48000,adelay=$VSMS|$VSMS,apad,atrim=0:$DUR[s5];\
[s1]asplit=2[s1o][s1m];[s2]asplit=2[s2o][s2m];[s3]asplit=2[s3o][s3m];\
[s4]asplit=2[s4o][s4m];[s5]asplit=2[s5o][s5m];\
[s1m][s2m][s3m][s4m][s5m]amix=inputs=5:normalize=0[mix]" \
 -map "[s1o]" -c:a pcm_s24le stems/L1_dialogue.wav \
 -map "[s2o]" -c:a pcm_s24le stems/L2_foley.wav \
 -map "[s3o]" -c:a pcm_s24le stems/L3_cartoon_sfx.wav \
 -map "[s4o]" -c:a pcm_s24le stems/L4_ambience.wav \
 -map "[s5o]" -c:a pcm_s24le stems/L5_quran.wav \
 -map "[mix]" -c:a pcm_s24le MASTER_pre.wav
```

Notes: no `atempo`/EQ/comp/reverb anywhere near `[4:a]` — placement only.
If L6 music was owner-ordered, add it as a 6th input with the `MUTE`
expression (300 ms fades: replace 0.12/0.15) and `amix=inputs=6`.
Multiple verses: one L5 stem, one `adelay` branch per verse, mute/duck
expressions become products of per-verse gain expressions.

## 2. Two-pass loudnorm to −14 LUFS / TP −1.5 dBTP

```bash
# pass 1: measure
ffmpeg -i MASTER_pre.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2> loudnorm1.log
# read input_i / input_tp / input_lra / input_thresh / target_offset from the JSON, then:
# pass 2: linear apply (measured_* from pass 1)
ffmpeg -i MASTER_pre.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=<input_i>:measured_TP=<input_tp>:measured_LRA=<input_lra>:measured_thresh=<input_thresh>:offset=<target_offset>:linear=true" \
  -ar 48000 -c:a pcm_s24le stems/MASTER.wav
```

Mux `stems/MASTER.wav` into the picture; re-measure loudness on the final
encoded file (AAC in MP4), not only the WAV. If `linear=true` is refused
(true-peak would exceed), fix the mix balance — never compress L5 to fit.

## 3. Per-stem QC measurements (fill STEM_QC.md)

```bash
# duration / format per stem
ffprobe -v error -show_entries stream=sample_rate,bits_per_sample -show_entries format=duration -of default=nw=1 stems/L5_quran.wav
# integrated LUFS + true peak per stem / master
ffmpeg -i stems/MASTER.wav -af loudnorm=I=-14:TP=-1.5:print_format=json -f null - 2>&1 | tail -15
# verse-window silence on L1/L2/L3 (must be <= -60 dBFS max): window VS..VE
ffmpeg -i stems/L1_dialogue.wav -af "atrim=$VS:$VE,astats=metadata=1:reset=0" -f null - 2>&1 | grep -E "RMS level|Peak level" | tail -2
# L4 duck depth: RMS in verse window vs RMS in 2s before the down-ramp
ffmpeg -i stems/L4_ambience.wav -af "atrim=$VS:$VE,astats=metadata=1:reset=0" -f null - 2>&1 | grep "RMS level" | tail -1
ffmpeg -i stems/L4_ambience.wav -af "atrim=$(python3 -c "print($VS-2.5)"):$(python3 -c "print($VS-0.5)"),astats=metadata=1:reset=0" -f null - 2>&1 | grep "RMS level" | tail -1
#   duck_dB = RMS_verse - RMS_before  ->  PASS at -14 +/- 1 dB
# L5 identity vs verified source: duration equal, sha256 of source in ledger;
#   stem segment VS..VE cross-checks by ear + waveform (placement only).
# null test: stems sum minus MASTER_pre
ffmpeg -i stems/L1_dialogue.wav -i stems/L2_foley.wav -i stems/L3_cartoon_sfx.wav \
       -i stems/L4_ambience.wav -i stems/L5_quran.wav -i MASTER_pre.wav \
  -filter_complex "[0:a][1:a][2:a][3:a][4:a]amix=inputs=5:normalize=0[sum];[5:a]volume=-1[neg];[sum][neg]amix=inputs=2:normalize=0,astats=metadata=1:reset=0" \
  -f null - 2>&1 | grep "RMS level" | tail -1   # PASS <= -60 dBFS
```

## 4. Paginated text sync (EDL side)

Record in the EDL before render:
`verse_pages: [{page, text_exact, t_in, t_out}]` with
`t_in = onset(first word of page) − 0.100`, `t_out = t_in(next page)`,
last `t_out = VE + 0.8`; page breaks at waqf boundaries, 2.5–6 s/page,
crossfade 150–250 ms, credit line under the text. Proof frame (enlarged)
+ human text check are gates, per SKILL.md §L5.

## Synthetic verification (2026-12-21)

Recipe run 2026-12-21 on synthetic stems (L1 440 Hz, L2 880, L3 1320,
L4 220 Hz, verse 660 Hz 4 s at VS=6, DUR=14) [measured]: L1 verse-window
peak/RMS = −inf (muted), L4 RMS −38.06 dB before → −52.03 dB in verse =
**duck −13.97 dB**, L5 present only in verse window (−34.99 dB RMS,
−inf outside), null test **−145.9 dBFS**, master after two-pass loudnorm
**−14.02 LUFS, TP −11.18 dBTP**. Re-run this synthetic check before
trusting any edit to the expressions above.
