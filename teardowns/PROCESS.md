# Hourly teardown process

Rule: every number is measured from the playing video or read off the page. What cannot be seen (click-through, retention, audience mix, posting time effects) is written as "not visible", never estimated.

Tools (all in /downloads/studio/teardowns/):
- res.js : run in the cloud browser on a YouTube results page. Returns [href, text] with views.
- cap2.js : run on a watch or shorts page. Samples every frame (motion diff), a JPEG every 0.5 s (2 s if over 60 s), and the audio (RMS, centroid) while it plays. Returns "started ..." (retry if "novideo").
- fn.sh : bash functions grab <id> (navigate, start, wait until done) and collect <id> (pull data to /tmp/ref/<id>, copy to the other box). Run in the tools box.
- analyze.py <id> : in the workspace box. Makes sheets and the measured numbers.
Video URL: shorts at /shorts/<id>, long at /watch?v=<id>.
yt-dlp is refused by the bot check, so no file download.

Per video: open, measure, read sheets (5 images max per call), write lessons per discipline (script, directing, marketing, suspense, presentation, title, thumbnail) as rules a film can obey, append to the skills under "Lessons from teardowns", log in INDEX.md, one short report to the parent.
Thumbnail: only what the feed card shows (frame image from i.ytimg.com/vi/<id>/ ) can be described. Click-through is not visible.

Candidates found (views read from search pages 2026-12-10 19:03 to 19:05), above 13M:
- 8TRNiaYDchM Kevin Hart motivational speech 40M (talking head)
- ipxkqTZj6P8 failed strategies of predator mosquito 55M (animation story)
- Q0BOH_s9gSU Such a great quote 26M (text/quote)
- AgsHs9AnKvk Coca-Cola's Best Marketing Idea Ever 36M (marketing)
- p9O7gTVIf6Q Sell Me This Pen 43M (sales)
- GnDuL25XJmk Sell Me This Pen Wolf of Wall Street 17M (sales)
- 7fLqPBK_Z9o What Is Some Good Advice 30M
- fHyQSQd6fQ4 Mindset Is Everything 20M
- nh37LqGWfwU Not a monster 6 stickman 28M
- uwitWUcnC7U Never loose hope 88M
- IQ14AVePD_g How Life Starts 65M
- jWFAWvPGqt4 Be silent in these 3 things 27M
- /watch?v=jVPR4mnGHiw Banque Misr "مذهل .. مدهش" 84M (Arabic, Egyptian, 2:38, ad as motivation)
- /watch?v=IzMLoImoJQI Banque Misr "يا معافر .. كمل للاخر" 62M (Arabic)
- /watch?v=xDMsDCem80U "أنا الممكن" 47M (Arabic)
No Arabic SHORT above 13M was found by search on 2026-12-10; the Arabic ones above 13M are long-form Egyptian ads.
- gate.py replaced 19:14 with evaluator's version (letterbox check).

## State after run 2026-12-10 19:18-19:35 (7 of 10)
Done: 8TRNiaYDchM (talking head), ipxkqTZj6P8 (wordless story), p9O7gTVIf6Q (sales), AgsHs9AnKvk (marketing case study), jVPR4mnGHiw (Arabic brand anthem, long), Q0BOH_s9gSU (podcast talking head), nh37LqGWfwU (stickman).
Still missing for the brief's variety: a genuinely text-only video. Q0BOH_s9gSU was listed as text-only but is a talking head. Need to find and verify a quote-card style short above 13M.
Candidates left: GnDuL25XJmk, 7fLqPBK_Z9o, fHyQSQd6fQ4, uwitWUcnC7U, IQ14AVePD_g, jWFAWvPGqt4, IzMLoImoJQI, xDMsDCem80U.
Snag: a lease can wedge - navigate, execute-js and create-tab all time out on a live tab. Report that lease failed, release it, take a fresh one; the video then captures normally. Do not keep retrying the wedged tab.
Views check: read viewCount from ytInitialPlayerResponse on the /watch URL; the shorts page often omits it.

## Ten of ten done, 2026-12-10 19:53. STOPPED on the parent's instruction (budget).
Set covers: talking head x2 (8TRNiaYDchM, jWFAWvPGqt4), wordless story (ipxkqTZj6P8), stickman (nh37LqGWfwU), sales (p9O7gTVIf6Q), marketing case study (AgsHs9AnKvk), text-led one shot (uwitWUcnC7U), illustrated zero-cut story (fHyQSQd6fQ4), podcast clip (Q0BOH_s9gSU), Arabic brand anthem (jVPR4mnGHiw).
Open gap: no genuinely text-only video above 13M was found or verified. A view-sorted search returned only long low-view compilations. Do not fill it with a video that is not text-only; find and verify one first.
Nothing new to start until the budget resets. The hourly wake now holds once ten entries are logged.
