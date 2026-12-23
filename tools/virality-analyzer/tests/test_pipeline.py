import os, subprocess, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from virality.pipeline import (title_signals, text_signals, parse_transcript,
                               retention_csv, analyze, clamp, score_video)

class TestSignals(unittest.TestCase):
    def test_title_curiosity_and_length(self):
        s = title_signals("Why Nobody Told You This Secret?")
        self.assertTrue(s["curiosity_hits"]); self.assertEqual(s["chars"], 32)
    def test_title_duplication(self):
        s = title_signals("He Lost An Arm", thumb_text="HE LOST AN ARM?!")
        self.assertGreater(s["thumb_duplication"], 0.6)
    def test_text_emotion_arabic(self):
        s = text_signals("تعبت سنين وخوف وفشل وبعدين نجاح؟")
        self.assertGreaterEqual(s["emotion_hits"], 3); self.assertEqual(s["questions"], 1)
    def test_parse_srt(self):
        with tempfile.NamedTemporaryFile("w", suffix=".srt", delete=False) as f:
            f.write("1\n00:00:00,000 --> 00:00:02,000\nStop. Why do you fail?\n\n"
                    "2\n00:00:02,000 --> 00:00:05,000\nBecause fear wins.\n")
            name = f.name
        cues = parse_transcript(name)
        self.assertEqual(len(cues), 2); self.assertEqual(cues[0]["start"], 0.0)
    def test_retention_csv(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("second,pct\n0,100\n1,80\n2,79\n3,50\n"); name = f.name
        r = retention_csv(name)
        self.assertTrue(r["available"]); self.assertEqual(r["biggest_drops"][0]["at"], 2.0)
    def test_clamp(self): self.assertEqual(clamp(150), 100); self.assertEqual(clamp(-5), 0)

def _frames(changes, sigs=None):
    fr = []
    for i, c in enumerate(changes):
        d = {"t": round(i * 0.5, 2), "brightness": 120, "contrast": 30, "colorfulness": 20,
             "change": c, "black_frac": 0.0}
        if sigs: d["sig"] = sigs[i]
        fr.append(d)
    return fr

META = {"duration_s": 12.0, "aspect": 0.5625, "has_audio": True, "mode": "video"}
AUDIO = {"available": True, "mean_db": -18, "max_db": -2, "longest_silence_s": 0.2}
CUES = [{"start": 0, "end": 2, "text": "ليه بتخسر كل مرة؟ الخوف بيكسب لما تستنى. تعبت سنين؟"},
        {"start": 2, "end": 4, "text": "النجاح مش حظ. الفشل بيعلّمك. اسأل نفسك ليه."}]

class TestMotionIsNotRetention(unittest.TestCase):
    def test_hook_does_not_pay_for_motion(self):
        """A big visual change in the first 3s must not raise the hook score."""
        static = _frames([0.0] * 24)
        flashy = _frames([0.0, 90.0, 0.0] + [0.0] * 21)
        a = score_video(META, static, AUDIO, CUES, title_signals("Why You Fail?"),
                        {"available": False}, "shorts")
        b = score_video(META, flashy, AUDIO, CUES, title_signals("Why You Fail?"),
                        {"available": False}, "shorts")
        hook = lambda r: [d for d in r["dimensions"] if d["name"] == "hook_0_3s"][0]["score_0_10"]
        self.assertEqual(hook(a), hook(b))
        self.assertLessEqual(b["score"], a["score"])

    def test_head_insert_is_flagged_and_costs_nothing_by_itself(self):
        """A tail frame dropped at the head is followed by a hard cut back to the real
        first frame. It is flagged by name; the cut is what pays."""
        clean = _frames([0.0] * 24, [(10, 10, 10, 10)] + [(20, 20, 20, 20)] * 23)
        changes = [0.0] * 24
        changes[1] = 40.0          # frame 0 -> frame 1 is a cut: the insert ends here
        inserted = _frames(changes, [(90, 90, 90, 90)] + [(20, 20, 20, 20)] * 22 + [(90, 90, 90, 90)])
        a = score_video(META, clean, AUDIO, CUES, title_signals("Why You Fail?"),
                        {"available": False}, "shorts")
        b = score_video(META, inserted, AUDIO, CUES, title_signals("Why You Fail?"),
                        {"available": False}, "shorts")
        self.assertFalse(a["head_insert"]); self.assertTrue(b["head_insert"])
        self.assertFalse(b["open_equals_close"])
        # flagged by name, and the flag itself costs nothing: the cut it reports is what
        # pays, through the transient penalty
        self.assertFalse([p for p in b["penalties"] if "own last frame" in p["reason"]])
        self.assertLess(b["score"], a["score"])

    def test_loop_opening_on_the_closing_frame_is_not_a_fault(self):
        """A film that opens on the frame it closes on (a loop, or before/after) is a
        design choice: it is flagged for the record and costs nothing."""
        same_sig = [(90, 90, 90, 90)] + [(20, 20, 20, 20)] * 22 + [(90, 90, 90, 90)]
        loop = _frames([0.0] * 24, same_sig)                 # frame 0 == frame 23, no cut
        clean = _frames([0.0] * 24, [(10, 10, 10, 10)] + [(20, 20, 20, 20)] * 23)
        a = score_video(META, clean, AUDIO, CUES, title_signals("Why You Fail?"),
                        {"available": False}, "shorts")
        b = score_video(META, loop, AUDIO, CUES, title_signals("Why You Fail?"),
                        {"available": False}, "shorts")
        self.assertTrue(b["open_equals_close"]); self.assertFalse(b["head_insert"])
        self.assertEqual(a["score"], b["score"])
        self.assertEqual(len(a["penalties"]), len(b["penalties"]))

    def test_clean_film_below_60_on_proxies_is_a_fix_not_a_reject(self):
        """A film whose measured dimensions earn >= 60 must not be REJECTed on motion proxies.

        Real case: a static film (no motion at all) with a bland first 3 seconds and a
        strong script. The motion proxies hold it at 55.8 while the dimensions that
        measure the film itself earn 66.0. It gets a fix list with a note, not a REJECT.
        """
        cues = [{"start": 0, "end": 3, "text": "ده كلام عادي عن الشغل والوقت"},
                {"start": 3, "end": 6, "text": "الخطة بتفشل لما مش بتتقاس. اسأل نفسك ليه؟"},
                {"start": 6, "end": 11.5, "text": "الخطة بتفشل لما مش بتتقاس. اسأل نفسك ليه؟"}]
        r = score_video(META, _frames([0.0] * 24), AUDIO, cues,
                        title_signals("Why You Fail? 3 Reasons"), {"available": False}, "shorts")
        self.assertLess(r["score"], 60)
        self.assertGreaterEqual(r["score_without_motion_proxies"], 60)
        self.assertTrue(r["verdict"].startswith("FIX"), r["verdict"])
        self.assertNotIn("REJECT", r["verdict"])

class TestScriptMode(unittest.TestCase):
    def test_script_scores_and_gates(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("Stop! Why do you fail every time? Fear wins when you wait. "
                    "You lose 365 days. But hope plus action wins. Which one are you?")
            name = f.name
        r = analyze(name, script=name, title="Why Fear Wins Every Time?")
        self.assertTrue(0 <= r["score"] <= 100)
        self.assertEqual(len(r["dimensions"]), 11)
        self.assertLessEqual(r["viral_probability_interval_pct"][1], 35)
        self.assertIn("verdict", r)
    def test_arabic_garble_veto(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("Why do you fail? Fear wins. Which one are you?"); name = f.name
        r = analyze(name, script=name, arabic_garbled=True)
        self.assertIn("veto", r["verdict"])

    def test_script_mode_no_visual_penalties(self):
        # BEFORE gate: frames do not exist yet, so black-frame/dead-zone
        # penalties must not fire; advice comes from text dimensions.
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("You worked for years and nothing grew? Why? "
                    "Fear made you run from your dream. Which one are you?")
            name = f.name
        r = analyze(name, script=name, title="Years of work, nothing grew?")
        reasons = " ".join(x["reason"] for x in r["penalties"])
        self.assertNotIn("Black", reasons)
        self.assertNotIn("Dead zone", reasons)
        self.assertGreater(r["score"], 40)

class TestCLI(unittest.TestCase):
    def test_cli_script_exit_code(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("Stop! Why? Fear and hope. Which one are you?"); name = f.name
        root = os.path.join(os.path.dirname(__file__), "..")
        p = subprocess.run([sys.executable, "-m", "virality", "analyze",
                            "--script", name, "--title", "Why Fear Wins?"],
                           cwd=root, capture_output=True, text=True)
        self.assertIn("Virality Report", p.stdout)
        self.assertIn(p.returncode, (0, 2, 3))

if __name__ == "__main__":
    unittest.main()
