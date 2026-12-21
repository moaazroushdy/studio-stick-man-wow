#!/usr/bin/env python3
"""Build the frame table for the Closa film «بكام» from the eight script sentences.

    python3 skills/sentence-to-image/examples/bkam/build_frames.py

Writes frames.json and PROMPTS.md beside this file. The prompts are assembled from the frame
records by the same function that writes them here - nothing is typed twice, so a prompt cannot
drift from the frame it describes.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))

FILM = "bkam"

# frames that exist as images. A read of a written description is not a gate (SKILL.md §7),
# so a frame without an image can only be unverified.
GENERATED = {"s01b", "s08a"}

CHARACTER = {
    "name": "Lamis",
    "reference_images": ["closa-shorts-line/assets/f2b-1-mall.png", "closa-shorts-line/assets/f2b-6-roof.png"],
    "wardrobe_look": "the approved reference look - dark green satin blouse with a high gathered neckline, cream high-waisted trousers",
    "face_lock": "dark brown hair in a loose updo with face-framing strands, warm brown eyes, defined brows, small gold hoops",
    "modesty_check": "on the generated image only: face, neck, hands and forearms; long sleeves, high neckline, nothing tight or sheer",
}

CHANNEL = {
    "name": "Closa",
    "canvas": [1080, 1920],
    "fps": 30,
    "palette": "warm showroom gold on deep charcoal",
    "caption_band": [1240, 1460],
    "safe_zones": "faces and props stay out of the top 12% and the bottom 24%",
}

WARDROBE = ("dark green satin blouse with a high gathered neckline and long sleeves gathered at the "
            "cuff, cream high-waisted wide-leg trousers, small gold hoops - the outfit in the reference still")
STYLE = ("editorial commercial still, 50mm-equivalent, shallow depth of field, warm showroom gold "
         "against deep charcoal, natural skin texture, fine film grain, no plastic skin")
NEGATIVE = ("no text, no letters, no numbers, no watermark, no logo, no extra fingers, no face change, "
            "no different outfit, no open neckline, no short sleeves, no bare shoulders, "
            "no second woman, no cartoon, no illustration")
SUBJECT = ("the same woman as the reference image - dark brown hair in a loose updo with face-framing "
           "strands, warm brown eyes, defined brows, small gold hoops. Keep her face and her outfit "
           "exactly as in the reference; change only pose, expression, gaze, hands and background.")

SET_COUNTER = ("jewellery showroom: polished counter in the lower third, deep charcoal wall behind, "
               "soft bokeh of lit glass display cases, warm gold rim light from the left")
SET_TOP = ("jewellery showroom counter from above: pale polished stone surface filling the frame, "
           "warm gold reflections, a dark blurred floor at the top edge")

SENTENCES = [
    {"i": 1, "text": "العميل سأل بكام؟ والخوف من إنك تخسره خلاك ترد بالسعر. متجاوبش.", "start": 0.30, "end": 6.34},
    {"i": 2, "text": "مش هزار. السؤال ده معناه إنه لسه مش شايف الفرق.", "start": 6.64, "end": 10.92},
    {"i": 3, "text": "لما ترد بالسعر بدري، انت حوّلت البيع لمقارنة أرقام.", "start": 11.22, "end": 15.86},
    {"i": 4, "text": "وساعتها أرخص واحد يكسب، مهما كنت شاطر.", "start": 16.16, "end": 20.28},
    {"i": 5, "text": "اللي بيعمله البايع الشاطر إنه بيجاوب بسؤال.", "start": 20.58, "end": 24.74},
    {"i": 6, "text": "بكام؟ — قبل ما نتكلم في السعر، إيه اللي خلاك تدور علينا؟", "start": 25.04, "end": 29.84},
    {"i": 7, "text": "الرد ده بيفتحلك المشكلة الحقيقية، واللي بيدفع فيها.", "start": 30.14, "end": 34.58},
    {"i": 8, "text": "العميل مش بيشتري سعر. العميل بيشتري الفرق اللي هيحسه.", "start": 34.88, "end": 39.80},
]

FRAMES = [
    dict(id="s01a", sentence_index=1, hinge="before «الخوف»", duration_s=3.02,
         why="the question arrives before she has decided anything",
         load_bearing="object", two_shot=True, screen_side="Lamis screen-left, customer screen-right",
         shot=dict(size="MCU", angle="over his right shoulder", lens_mm=35, height="her eye row",
                   reason="the viewer must see the price land on her, so the camera stands where he stands"),
         action="a man's hand slides a blank cream card across the counter to her; her right hand comes down to meet it",
         pose="standing behind the counter, weight settling back onto the rear foot, right hand reaching down to the card",
         face="brows lifting, lips parting a little, eyes steady on the card",
         gaze=dict(target="the card on the counter", direction="down-right"),
         object=dict(name="blank cream price card on the counter", hand="his, then hers", position="lower third, just right of centre", state="sliding to a stop under her fingers"),
         set=SET_COUNTER,
         composition=dict(subject_box=[0.20, 0.16, 0.52, 0.52], negative_space="upper left and the caption band, kept clear",
                          safe_zone_check="face between 18% and 40% of frame height"),
         motion=dict(camera="push_in 1.00 -> 1.05", body="one breath, one blink"),
         transition="cut",
         caption=dict(text="سأل بكام؟", **{"in": 0.30, "out": 3.32}),
         mute_read="he has just put a price in front of her",
         file="s01a_price_lands.png"),

    dict(id="s01b", sentence_index=1, hinge="after «بكام؟»", duration_s=3.02,
         why="the fear that produces the wrong answer, before the answer",
         load_bearing="object", two_shot=False, screen_side="Lamis screen-left",
         shot=dict(size="CU", angle="eye level", lens_mm=85, height="her eye row",
                   reason="a decision is happening inside her; head and chest only, her face fills the upper half"),
         action="her fingers clamp the small card against her chest, pressing so the card bows slightly under the thumb; she looks down at it",
         pose="shoulders drawn in, elbows tight to the ribs, the card pinned flat against her chest by four fingers and a thumb",
         face="brows pinched and pulled together, lids lowered, lips parted but not speaking, jaw tight",
         gaze=dict(target="the card in her own hand", direction="down-left"),
         object=dict(name="the price card gripped in her hand", hand="right", position="chest height, screen-left of centre", state="bowed under the thumb, fingertips pressing into the surface, knuckles pale"),
         set=SET_COUNTER + ", the customer's shoulder a dark mass at frame-right",
         composition=dict(subject_box=[0.14, 0.06, 0.72, 0.68], negative_space="upper right, kept clear for the caption",
                          safe_zone_check="face between 10% and 48% of frame height"),
         motion=dict(camera="push_in 1.00 -> 1.07", body="one breath, one blink, the grip tightening"),
         transition="cut",
         caption=dict(text="الخوف من إنك تخسره", **{"in": 3.32, "out": 6.34}),
         mute_read="she is afraid of the price she is holding",
         file="s01b_fear_grip.png"),

    dict(id="s02", sentence_index=2, hinge="whole sentence", duration_s=4.28,
         why="he is asking for a price because he cannot see a difference",
         load_bearing="object", two_shot=True, screen_side="Lamis screen-left, customer screen-right",
         shot=dict(size="MS", angle="eye level", lens_mm=50, height="her chest",
                   reason="two things must be seen side by side for the point to land"),
         action="she leans in and lays her open left palm above two identical cream boxes standing side by side on the counter",
         pose="leaning in over the counter, left palm open above the boxes, right hand holding the card face-down at her hip",
         face="one brow raised, one corner of the mouth flat, eyes on him",
         gaze=dict(target="his eyes", direction="up-right"),
         object=dict(name="two identical cream boxes side by side", hand="left, palm open above them", position="lower centre of frame", state="identical, untouched, lid seams lined up"),
         set=SET_COUNTER,
         composition=dict(subject_box=[0.24, 0.20, 0.56, 0.48], negative_space="top third for the caption",
                          safe_zone_check="both boxes inside the lower 55%, faces above 18%"),
         motion=dict(camera="pull_back 1.06 -> 1.00", body="one breath, a small nod"),
         transition="cut",
         caption=dict(text="لسه مش شايف الفرق", **{"in": 6.64, "out": 10.92}),
         mute_read="he is looking at two things that are the same and asking about one of them",
         file="s02_no_difference.png"),

    dict(id="s03a", sentence_index=3, hinge="after «بدري»", duration_s=2.32,
         why="the price is handed over before anything else is said",
         load_bearing="object", two_shot=False, screen_side="no faces, counter only",
         shot=dict(size="INSERT", angle="high angle 40 degrees", lens_mm=50, height="counter level",
                   reason="the hand-off is the whole beat; a face would dilute it"),
         action="she pushes the card across the counter toward his side before he reaches for it; his open hand rests on the counter and does not move",
         pose="not in frame - only her forearm and her fingers still on the card's edge",
         face="not in frame",
         gaze=dict(target="not in frame", direction="not in frame"),
         object=dict(name="the price card sliding across the counter", hand="right, just released", position="diagonal across the lower half", state="travelling away from her hand, untouched at the far end"),
         set=SET_TOP,
         composition=dict(subject_box=[0.30, 0.45, 0.42, 0.30], negative_space="upper third clear",
                          safe_zone_check="hand and card inside the middle band, clear of the bottom 24%"),
         motion=dict(camera="truck right 1.00 -> 1.04", body="the card travelling, his hand staying put"),
         transition="cut",
         caption=dict(text="ردّيت بالسعر بدري؟", **{"in": 11.22, "out": 13.54}),
         mute_read="she puts the price in front of him before he asks for it",
         file="s03a_price_handed.png"),

    dict(id="s03b", sentence_index=3, hinge="whole sentence, second half", duration_s=2.32,
         why="the sale has become a line of numbers",
         load_bearing="object", two_shot=False, screen_side="Lamis screen-right",
         shot=dict(size="WS", angle="high angle 30 degrees", lens_mm=35, height="above the counter",
                   reason="the comparison is a shape on a surface; it must be seen whole"),
         action="she pulls both hands back to her sides and stands straight; four blank cards lie in a row on the counter",
         pose="standing straight, hands withdrawn to her sides, chin down",
         face="lips pressed, eyes down",
         gaze=dict(target="the row of cards", direction="down-centre"),
         object=dict(name="four blank cards in a row", hand="none, laid out", position="lower third, evenly spaced", state="hers at the near end, three others beyond it"),
         set=SET_TOP,
         composition=dict(subject_box=[0.10, 0.30, 0.80, 0.40], negative_space="upper third for the caption",
                          safe_zone_check="row inside the lower half, clear of the caption band"),
         motion=dict(camera="pull_back 1.05 -> 1.00", body="her shoulders dropping"),
         transition="cut",
         caption=dict(text="البيع بقى مقارنة أرقام", **{"in": 13.54, "out": 15.86}),
         mute_read="her price is now one of four prices in a row",
         file="s03b_row_of_prices.png"),

    dict(id="s04", sentence_index=4, hinge="whole sentence", duration_s=4.12,
         why="the cheapest wins, and she has just entered that race",
         load_bearing="object", two_shot=False, screen_side="Lamis screen-left",
         shot=dict(size="MCU", angle="low angle from counter level", lens_mm=50, height="counter level",
                   reason="looking up at her makes the loss land on her face"),
         action="his index finger pushes one card forward; the other three slide aside; her hand is still open in the air",
         pose="her hand open in the air, fingers spread, as if releasing; weight back",
         face="jaw tight, eyes narrowed down",
         gaze=dict(target="the card his finger is pushing forward", direction="down-right"),
         object=dict(name="one card pushed forward by his finger", hand="his index finger", position="lower right of centre", state="the other three fanned aside"),
         set=SET_TOP,
         composition=dict(subject_box=[0.26, 0.34, 0.52, 0.44], negative_space="top third for the caption",
                          safe_zone_check="hand and face clear of the bottom 24%"),
         motion=dict(camera="push_in 1.00 -> 1.06", body="her fingers closing slowly"),
         transition="cut",
         caption=dict(text="وأرخص واحد بيكسب", **{"in": 16.16, "out": 20.28}),
         mute_read="one card has been chosen out of the row, and it is not the one she wants",
         file="s04_cheapest_wins.png"),

    dict(id="s05", sentence_index=5, hinge="whole sentence", duration_s=4.16,
         why="the good seller answers the price question with a question",
         load_bearing="pose", two_shot=True, screen_side="Lamis screen-left, customer screen-right",
         shot=dict(size="MS", angle="eye level", lens_mm=50, height="her eye row",
                   reason="the reversal is in her posture, and the posture needs room"),
         action="she leans back, plants her weight on the rear foot and raises her right index finger at chest height",
         pose="weight on the rear foot, spine straight, chin slightly up, right index finger raised, left hand open at her side",
         face="brows level, a small closed-mouth smile, eyes steady",
         gaze=dict(target="his eyes", direction="up-right"),
         object=dict(name="her raised index finger", hand="right", position="chest height, centre of frame", state="held still, pointing up"),
         set=SET_COUNTER + ", his hand frozen on the card in the near foreground, out of focus",
         composition=dict(subject_box=[0.30, 0.12, 0.50, 0.60], negative_space="right third, his out-of-focus shoulder",
                          safe_zone_check="finger tip and face inside the middle 70%"),
         motion=dict(camera="push_in 1.00 -> 1.05", body="one breath, the finger steady"),
         transition="cut",
         caption=dict(text="البايع الشاطر بيجاوب بسؤال", **{"in": 20.58, "out": 24.74}),
         mute_read="she has stopped the deal and is about to ask something",
         file="s05_finger_raised.png"),

    dict(id="s06a", sentence_index=6, hinge="after «بكام؟»", duration_s=2.40,
         why="the price question is repeated and physically stopped",
         load_bearing="object", two_shot=True, screen_side="Lamis screen-left, customer screen-right",
         shot=dict(size="MCU", angle="over her left shoulder", lens_mm=35, height="her shoulder",
                   reason="the viewer must be on her side when her hand stops him"),
         action="he lifts the card again; her flat palm comes into frame and stops in front of it",
         pose="her arm extended across the frame, palm flat and vertical",
         face="only the edge of her profile at frame-left",
         gaze=dict(target="the palm she has raised", direction="off-frame right"),
         object=dict(name="her flat palm in front of the raised card", hand="right", position="centre of frame, between them", state="palm out, fingers together"),
         set=SET_COUNTER,
         composition=dict(subject_box=[0.34, 0.28, 0.46, 0.40], negative_space="top third for the caption",
                          safe_zone_check="palm and card inside the middle band"),
         motion=dict(camera="push_in 1.00 -> 1.06", body="his hand stopping"),
         transition="cut",
         caption=dict(text="بكام؟", **{"in": 25.04, "out": 27.44}),
         mute_read="she is stopping the price question with her hand",
         file="s06a_palm_stop.png"),

    dict(id="s06b", sentence_index=6, hinge="second half: the counter-question", duration_s=2.40,
         why="the question she asks instead of the price",
         load_bearing="gaze", two_shot=True, screen_side="Lamis screen-left, customer screen-right",
         shot=dict(size="CU", angle="profile", lens_mm=85, height="her eye row",
                   reason="the turn happens in her eyes, across the axis to him"),
         action="she holds the palm out and turns her eyes fully onto his",
         pose="palm still out at chest height, head tilted eight degrees",
         face="brows slightly up, eyes steady, mouth closed",
         gaze=dict(target="his eyes", direction="right, level"),
         object=dict(name="her open palm", hand="right", position="lower left of frame", state="held out, still"),
         set=SET_COUNTER,
         composition=dict(subject_box=[0.16, 0.14, 0.50, 0.58], negative_space="right half where he stands, out of focus",
                          safe_zone_check="eye line at 28% of frame height"),
         motion=dict(camera="push_in 1.00 -> 1.05", body="one blink"),
         transition="cut",
         caption=dict(text="إيه اللي خلاك تدور علينا؟", **{"in": 27.44, "out": 29.84}),
         mute_read="she is asking him something instead of answering",
         file="s06b_counter_question.png"),

    dict(id="s07", sentence_index=7, hinge="whole sentence", duration_s=4.44,
         why="the real problem is opened on the counter, not argued",
         load_bearing="object", two_shot=True, screen_side="Lamis screen-left, customer screen-right",
         shot=dict(size="MCU", angle="high angle 45 degrees over her shoulder", lens_mm=50, height="her shoulder",
                   reason="the page must be read as the thing that matters now"),
         action="she opens a leather folder flat on the counter and lands her index finger on a sheet inside it",
         pose="leaning over the counter, both hands on the folder, right index finger pressing the sheet",
         face="soft, focused, lips slightly parted",
         gaze=dict(target="the circled sheet", direction="down-centre"),
         object=dict(name="an open folder with a single sheet inside, a hand-drawn circle on it", hand="right index finger on the circle", position="lower centre of frame", state="opened flat, the circle at its centre"),
         set=SET_TOP,
         composition=dict(subject_box=[0.22, 0.36, 0.56, 0.40], negative_space="top third for the caption",
                          safe_zone_check="folder inside the middle band, above the caption zone"),
         motion=dict(camera="push_in 1.00 -> 1.07", body="her finger pressing once"),
         transition="cut",
         caption=dict(text="الرد ده بيفتح المشكلة الحقيقية", **{"in": 30.14, "out": 34.58}),
         mute_read="she has opened a page and is pointing at the thing that actually matters",
         file="s07_real_problem.png"),

    dict(id="s08a", sentence_index=8, hinge="after «سعر»", duration_s=2.46,
         why="he is not looking at the price at all: his eyes and his hand are already on the box",
         load_bearing="gaze", two_shot=True, screen_side="Lamis screen-left, customer screen-right",
         shot=dict(size="MCU", angle="over her shoulder", lens_mm=50, height="her shoulder",
                   reason="the refusal is where he looks, so the camera must show the card and what he looks at instead"),
         action="the card lies face-up on the counter between them, untouched; beyond it his hand is already lifting the cream box and his eyes are on it; she watches him look past the card",
         pose="her hands still flat on the counter; his forearm reaching past the card",
         face="her lips parted, brows lifting a little; the line of his jaw at the frame edge, out of focus",
         gaze=dict(target="his eyes on the box, hers on his face", direction="down-right, past the card"),
         object=dict(name="the price card lying ignored on the counter", hand="none, abandoned", position="lower centre foreground", state="face-up, untouched, slightly out of focus"),
         set=SET_COUNTER,
         composition=dict(subject_box=[0.20, 0.22, 0.62, 0.52], negative_space="upper third for the caption",
                          safe_zone_check="her face inside the middle 70%, card above the caption band"),
         motion=dict(camera="push_in 1.00 -> 1.06", body="his hand closing on the box"),
         transition="cut",
         caption=dict(text="العميل مش بيشتري سعر", **{"in": 34.88, "out": 37.34}),
         mute_read="he has stopped looking at the price and reached for the product",
         file="s08a_price_away.png"),

    dict(id="s08b", sentence_index=8, hinge="second half: what he does buy", duration_s=2.46,
         why="the customer buys the difference he can feel, and both hands are on it",
         load_bearing="object", two_shot=True, screen_side="Lamis screen-left, customer screen-right",
         shot=dict(size="MCU", angle="slight low angle", lens_mm=50, height="chest",
                   reason="two hands on one object is the image of agreement"),
         action="his hand and hers both hold the same cream box; her thumb turns it to show a detail",
         pose="both leaning in over the counter, his hand and hers on the box, her thumb turning it",
         face="both soft, small smiles, eyes down on the box",
         gaze=dict(target="the box between their hands", direction="down-centre"),
         object=dict(name="the product box held in both hands", hand="his and hers together", position="centre, chest height", state="turning slowly, lid seam catching the light"),
         set=SET_COUNTER,
         composition=dict(subject_box=[0.26, 0.22, 0.52, 0.50], negative_space="upper third for the caption",
                          safe_zone_check="hands and faces inside the middle 70%"),
         motion=dict(camera="pull_back 1.05 -> 1.00", body="the box turning a few degrees"),
         transition="cut",
         caption=dict(text="بيشتري الفرق اللي هيحسه", **{"in": 37.34, "out": 39.80}),
         mute_read="two people are holding the same object and looking at it together",
         file="s08b_shared_box.png"),
]


def prompt(f):
    shot = f["shot"]
    b = f["composition"]["subject_box"]
    return "\n".join([
        f"SHOT: {shot['size']}, {shot['angle']}, {shot['lens_mm']}mm, camera at {shot['height']}",
        f"SUBJECT: {SUBJECT}",
        f"WARDROBE: {WARDROBE}",
        f"ACTION: {f['action']}",
        f"FACE: {f['face']}",
        f"GAZE: {f['gaze']['target']} ({f['gaze']['direction']})",
        f"OBJECT: {f['object']['name']} - hand: {f['object']['hand']} - at {f['object']['position']} - {f['object']['state']}",
        f"SET: {f['set']}",
        f"COMPOSITION: subject at x {b[0]:.2f}-{b[0]+b[2]:.2f}, y {b[1]:.2f}-{b[1]+b[3]:.2f} of a 9:16 frame; "
        f"{f['composition']['negative_space']}; caption band y 1240-1460 empty",
        f"STYLE: {STYLE}",
        f"NEGATIVE: {NEGATIVE}",
    ])


def main():
    by_index = {s["i"]: s["text"] for s in SENTENCES}
    for n, f in enumerate(FRAMES, 1):
        f["sentence"] = by_index[f["sentence_index"]]
        f["order"] = n
        f["duration_frames"] = int(round(f["duration_s"] * CHANNEL["fps"]))
        f["prompt"] = prompt(f)
        generated = f["id"] in GENERATED
        f["generated"] = generated
        f["image"] = ("proof/" + f["file"].replace(".png", ".jpg")) if generated else None
        if f["id"] in ("s01b", "s08a"):
            f["mute_test"] = {
                "reader": "owner-side reader (Main), 2026-12-21, from the generated image alone",
                "independent": True,
                "verdict": "pass",
                "basis": "image",
            }
            if f["id"] == "s08a":
                f["mute_test"]["note"] = ("the calm smile and the hand under her chin read as 'she knows something', which would also fit sentence 5; the sentence was carried by the card left on the counter, not by her face")
        else:
            f["mute_test"] = {
                "reader": "none yet - a description was read on 2026-12-21 and is not counted",
                "independent": False,
                "verdict": "unverified",
                "basis": "none",
            }
    data = {
        "film": FILM,
        "language": "ar",
        "audio": {"file": "speech-20261221-134534.wav", "duration_s": 40.60},
        "character": CHARACTER,
        "channel": CHANNEL,
        "sentences": SENTENCES,
        "frames": FRAMES,
    }
    with open(os.path.join(HERE, "frames.json"), "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)

    lines = ["# «بكام» — the twelve frame prompts", "",
             "Generated by `build_frames.py` from `frames.json`; do not edit by hand.", "",
             "Eight sentences, twelve frames: sentences 1, 3, 6 and 8 run past 4.5 s, so each is split",
             "at its own hinge (owner's rule, 21 Dec 2026). Every prompt is pasted as it stands, with",
             "the character reference attached.", ""]
    for f in FRAMES:
        lines += [f"## {f['id']} · sentence {f['sentence_index']} · {f['duration_s']:.2f}s · {f['file']}", "",
                  f"**Sentence:** {f['sentence']}", "",
                  f"**Frame reads:** {f['mute_read']}", "",
                  f"**Carries it:** {f['load_bearing']} · **Hard cut at the end** · "
                  f"**Camera move:** {f['motion']['camera']}", "",
                  "```", f["prompt"], "```", ""]
    with open(os.path.join(HERE, "PROMPTS.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"wrote frames.json ({len(FRAMES)} frames) and PROMPTS.md")


if __name__ == "__main__":
    main()
