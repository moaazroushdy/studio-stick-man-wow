import os, shutil, subprocess, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from virality.pipeline import (title_signals, text_signals, parse_transcript,
                               retention_csv, analyze, clamp, score_video, to_markdown,
                               code_revision, to_table, json_cues, spoken_text_of_json,
                               read_state_text, _visual_hook_line)

class TestSignals(unittest.TestCase):
    def test_title_curiosity_and_length(self):
        s = title_signals("Why Nobody Told You This Secret?")
        self.assertTrue(s["curiosity_hits"]); self.assertEqual(s["chars"], 32)
    def test_title_duplication(self):
        s = title_signals("He Lost An Arm", thumb_text="HE LOST AN ARM?!")
        self.assertGreater(s["thumb_duplication"], 0.6)
    def test_text_emotion_arabic(self):
        s = text_signals("تعبت سنين وخوف وفشل وبعدين نجاح؟")
        # feelings and outcomes are counted apart: فشل and نجاح are stakes, not feelings, and
        # counting them as feelings is what let a question word pass for one before 2026-12-26
        self.assertEqual(sorted(s["emotion_matched"]), ["تعبت", "خوف"])
        self.assertEqual(sorted(s["stake_matched"]), ["فشل", "نجاح"])
        self.assertEqual(s["questions"], 1)

    def test_a_question_word_is_not_a_feeling(self):
        s = text_signals("ليه بتخسر كل مرة؟ ازاي؟")
        self.assertEqual(s["emotion_matched"], [])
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
        hook = lambda r: [d for d in r["dimensions"] if d["name"] == "hook_text_0_3s"][0]["score_0_10"]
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

    def test_a_static_film_is_not_charged_for_being_static(self):
        """Nothing in this rubric pays for motion, so a still film and a busy one score alike.

        The proxy floor that used to rescue a clean film from a motion proxy is gone with the
        motion: with no dimension paying for frame change, there is nothing left to rescue.
        """
        cues = [{"start": 0, "end": 3, "text": "ده كلام عادي عن الشغل والوقت"},
                {"start": 3, "end": 6, "text": "الخطة بتفشل لما مش بتتقاس. اسأل نفسك ليه؟"},
                {"start": 6, "end": 11.5, "text": "الخطة بتفشل لما مش بتتقاس. اسأل نفسك ليه؟"}]
        still = _frames([0.0] * 24)
        busy = _frames([0.0] + [9.0] * 23)
        a = score_video(META, still, AUDIO, cues, title_signals("Why You Fail? 3 Reasons"),
                        {"available": False}, "shorts")
        b = score_video(META, busy, AUDIO, cues, title_signals("Why You Fail? 3 Reasons"),
                        {"available": False}, "shorts")
        self.assertEqual(a["score"], b["score"])
        self.assertIsNone(a["score_without_motion_proxies"])
        self.assertNotIn("motion proxies", a["verdict"])

    def test_the_visual_hook_is_measured_and_the_score_says_it_does_not_read_it(self):
        """The parent's case: a real change in the first 3s left the hook number at 4/10.

        It still does, on purpose - a flash once bought 6.6 points - so the report stops
        calling that number the hook. The visual hook is its own measured number, and it
        moves when the frames move.
        """
        still = _frames([0.0] * 24)
        cut = _frames([0.0, 0.0, 0.0, 12.0, 0.0, 0.0, 14.0] + [0.0] * 17)
        a = score_video(META, still, AUDIO, CUES, title_signals("Why You Fail?"),
                        {"available": False}, "shorts")
        b = score_video(META, cut, AUDIO, CUES, title_signals("Why You Fail?"),
                        {"available": False}, "shorts")
        self.assertEqual(a["visual_hook"]["cuts_0_3s"], 0)
        self.assertEqual(b["visual_hook"]["cuts_0_3s"], 2)
        self.assertEqual(b["visual_hook"]["first_cut_s"], 1.5)
        self.assertEqual(a["visual_hook"]["mean_change_0_3s"], 0.0)
        self.assertGreater(b["visual_hook"]["mean_change_0_3s"], 2.0)
        hook = lambda r: [d for d in r["dimensions"] if d["name"] == "hook_text_0_3s"][0]
        self.assertEqual(hook(a)["score_0_10"], hook(b)["score_0_10"])
        self.assertIn("does not score", hook(a)["evidence"])
        self.assertIn("visual hook is measured", hook(a)["does_not_read"])

class TestTheWordListIsAWordList(unittest.TestCase):
    """A nine-line script about a deal lost, with the silence and the fear in the situation and
    none of the thirty words in the text, was scored 4.5/10 on feeling and charged 10 points."""

    def score(self, text):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write(text); name = f.name
        return analyze(name, script=name, title="صفقة خسرتها")

    def dim(self, r):
        return [d for d in r["dimensions"] if d["name"] == "emotion_words"][0]

    def test_matching_no_word_is_not_a_charge(self):
        r = self.score("وقفت قدام الباب. الرقم على الشاشة. قلت له خلاص. "
                       "قفلت اللابتوب. مشيت في الشارع. حد اتصل. مرديتش. "
                       "تاني يوم رحت نفس المكتب. مفيش حد. قعدت على الرصيف.")
        reasons = " ".join(p["reason"] for p in r["penalties"])
        self.assertNotIn("emotion", reasons.lower())

    def test_the_axis_scores_nothing_in_any_lane(self):
        for lane in ("general", "motivation", "sales"):
            r = self.score("وقفت قدام الباب. الرقم على الشاشة. قلت له خلاص.")
            d = [x for x in r["dimensions"] if x["name"] == "emotion_words"][0]
            self.assertEqual(d["weight"], 0.0, lane)
            self.assertEqual(d["points"], 0.0, lane)

    def test_it_prints_the_words_it_matched(self):
        r = self.score("الخوف خلاني أمشي، والفشل علّمني.")
        d = self.dim(r)
        self.assertIn("خوف", d["evidence"])          # the word that matched, printed
        self.assertIn("not a reading of feeling", d["evidence"])

    def test_every_dimension_says_what_it_reads(self):
        r = self.score("الخوف خلاني أمشي.")
        for d in r["dimensions"]:
            self.assertTrue(d["reads"], d["name"])
            self.assertTrue(d["does_not_read"], d["name"])
        emotion = self.dim(r)
        self.assertIn("fixed list", emotion["reads"])
        self.assertIn("feeling", emotion["does_not_read"])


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

class TestACountSaysWhatItCounts(unittest.TestCase):
    """Two rules the owner relayed on 2026-12-28 from a harvested skill (Agent-Reach, MIT): a count
    is not the content, and a blocked read is named instead of retried."""

    def test_the_visual_hook_count_says_what_it_counts(self):
        r = score_video(META, _frames([0.0] * 24), AUDIO, CUES, title_signals("Why You Fail?"),
                        {"available": False}, "shorts")
        vh = r["visual_hook"]
        self.assertIn("not a shot count", vh["cuts_0_3s_means"])
        self.assertIn("2 per second", vh["cuts_0_3s_means"])
        # the sentence travels with the number in the report, not only in the JSON
        self.assertIn("not shots", _visual_hook_line({"visual_hook": vh}))

    def test_a_failed_fetch_names_the_state_it_was_in(self):
        # four states, not one: each is reported as itself and none of them is retried
        for text, expected in (("ERROR: Sign in to confirm you're not a bot", "sign-in"),
                               ("HTTP Error 429: Too Many Requests", "rate-limited"),
                               ("ERROR: Video unavailable", "unavailable"),
                               ("timed out", "no answer")):
            state = read_state_text(text)
            self.assertEqual(state, expected, text)


class TestATranscriptThatIsASpec(unittest.TestCase):
    """The lane renders from a spec, so a spec is the natural thing to hand the analyzer. It used to
    fall through to the plain-text path: the whole JSON became one cue, and the text dimensions
    scored the file - its keys, its paths, every digit in it - instead of the film."""

    SPEC = ("/downloads/shortform-review-loop/examples/specs/"
            "q11-basair-machine.spec.json")

    def test_a_spec_gives_its_cues(self):
        if not os.path.exists(self.SPEC):
            self.skipTest("the review-loop specs are not on this box")
        cues = parse_transcript(self.SPEC)
        self.assertEqual(len(cues), 6)
        self.assertEqual(cues[0]["start"], 0.0)
        self.assertEqual(cues[0]["end"], 5.96)
        self.assertTrue(cues[0]["text"].startswith("التقوى"))

    def test_the_json_never_lands_in_the_text(self):
        if not os.path.exists(self.SPEC):
            self.skipTest("the review-loop specs are not on this box")
        text = " ".join(c["text"] for c in parse_transcript(self.SPEC))
        self.assertNotIn("cues_exact", text)
        self.assertNotIn("wav", text)

    def test_json_with_no_cue_list_is_refused_by_name(self):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            f.write('{"title": "t", "budget": 3}'); name = f.name
        with self.assertRaises(ValueError) as e:
            parse_transcript(name)
        self.assertIn("no cue list", str(e.exception))

    def test_a_script_json_is_read_as_its_spoken_fields(self):
        raw = '{"hook": "ليه بتخسر؟", "body": "الخوف بيكسب.", "tip": "اسأل", "cta": "اكتب"}'
        self.assertEqual(spoken_text_of_json(raw), "ليه بتخسر؟ الخوف بيكسب. اسأل اكتب")
        self.assertEqual(json_cues(raw), [])

    def test_the_cue_shapes_that_exist_are_all_read(self):
        for raw in ('{"cues_exact": [[0, 1.5, "أ"], [2, 3, "ب"]]}',
                    '{"captions": [{"start": 0, "end": 1.5, "text": "أ"}]}',
                    '{"timeline": [{"start_s": 0, "end_s": 1.5, "text": "أ"}]}',
                    '[{"start": 0, "end": 1.5, "text": "أ"}]'):
            self.assertTrue(json_cues(raw), raw)


class TestABatchIsOneTable(unittest.TestCase):
    """Tomorrow's batch: two or three films, one table, the score and every dimension per film.
    A full report per film put the comparable numbers in different places in each one."""

    def results(self):
        cues = [{"start": 0, "end": 2, "text": "ليه بتخسر كل مرة؟ الخوف بيكسب لما تستنى."}]
        out = []
        for title in ("ليه بتخسر؟", "قفل بموعد"):
            out.append(score_video(META, _frames([0.0] * 24), AUDIO, cues,
                                   title_signals(title), {"available": False}, "shorts"))
        return out

    def test_one_table_holds_every_film_and_every_dimension(self):
        rs = self.results()
        table = to_table(rs)
        self.assertEqual(table.count("| film | score"), 1)    # one score table, not one per film
        self.assertEqual(table.count("| film | visual hook"), 1)
        for name in [d["name"] for d in rs[0]["dimensions"]]:
            self.assertIn(name, table.split("\n")[2], f"{name} is not a column")
        self.assertIn("What each dimension reads", table)
        self.assertIn("What the other numbers read", table)

    def test_the_table_names_the_code_once(self):
        table = to_table(self.results())
        self.assertEqual(table.count("ran from commit"), 1)

    def test_the_scores_in_the_table_are_the_scores_in_the_result(self):
        rs = self.results()
        table = to_table(rs)
        for r in rs:
            self.assertIn(str(r["score"]), table)


class TestTheFirstRunFromAFreshClone(unittest.TestCase):
    """A day of films was scored from a checkout nobody fetched, and nothing in the report said so.
    Two things keep that from repeating: the report names the commit, and the analyzer runs from the
    repository root on the first try, with no install and no path step."""

    ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))

    def test_the_report_names_the_commit_it_ran_from(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("Stop. Why do you fail? Fear wins."); name = f.name
        r = analyze(name, script=name, title="Why Fear Wins?")
        rev = r["code_revision"]
        self.assertIn("commit", rev)
        self.assertNotEqual(rev["commit"], "")
        head = to_markdown(r)[:600]
        self.assertIn("ran from commit", head)
        self.assertIn(r["rubric"], head)

    def test_the_runner_works_from_the_repository_root(self):
        runner = os.path.join("tools", "virality-analyzer", "run.py")
        self.assertTrue(os.path.exists(os.path.join(self.ROOT, runner)), runner)
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
            f.write("Stop. Why do you fail? Fear wins."); name = f.name
        p = subprocess.run([sys.executable, runner, "analyze", "--script", name,
                            "--title", "Why Fear Wins?"],
                           capture_output=True, text=True, cwd=self.ROOT)
        # the exit code is the verdict (0 pass, 2 fix, 3 reject): what this checks is that the
        # analyzer ran at all from the root, with no install and no path step
        self.assertIn(p.returncode, (0, 2, 3), p.stderr[-800:])
        self.assertIn("ran from commit", p.stdout)

    def test_a_tree_that_is_not_a_checkout_says_so(self):
        rev = code_revision("/tmp")
        self.assertEqual(rev["commit"], "unknown")
        self.assertTrue(rev["why"])


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"),
                     "ffmpeg needed to build the two films")
class TestTwoRealFilmsDifferOnTheVisualHook(unittest.TestCase):
    """The parent's test, on real files: one film is still, the other changes at 1.1s and back at
    2.3s. The number for the visual hook must tell them apart."""

    def film(self, td, name, change):
        path = os.path.join(td, name)
        vf = ("drawbox=x=0:y=0:w=iw:h=ih:color=0xFF8800:t=fill:enable='between(t,1.1,2.3)'"
              if change else "null")
        subprocess.run(["ffmpeg", "-y", "-v", "error",
                        "-f", "lavfi", "-i", "color=c=0x102040:s=360x640:d=6:r=12",
                        "-f", "lavfi", "-i", "sine=frequency=300:duration=6",
                        "-vf", vf, "-shortest", "-pix_fmt", "yuv420p", path],
                       check=True)
        return path

    def test_the_still_film_and_the_changed_film_get_different_numbers(self):
        with tempfile.TemporaryDirectory() as td:
            srt = os.path.join(td, "t.srt")
            with open(srt, "w", encoding="utf-8") as f:
                f.write("1\n00:00:00,000 --> 00:00:02,000\nليه بتخسر كل مرة؟\n\n"
                        "2\n00:00:02,000 --> 00:00:05,000\nالخوف بيكسب لما تستنى.\n")
            still = analyze(self.film(td, "still.mp4", False), transcript=srt,
                            title="ليه بتخسر؟", platform="shorts")
            changed = analyze(self.film(td, "changed.mp4", True), transcript=srt,
                              title="ليه بتخسر؟", platform="shorts")
        self.assertEqual(still["visual_hook"]["cuts_0_3s"], 0)
        self.assertGreaterEqual(changed["visual_hook"]["cuts_0_3s"], 1)
        self.assertLess(still["visual_hook"]["mean_change_0_3s"],
                        changed["visual_hook"]["mean_change_0_3s"])
        # and the written-hook score is the same on both, which is the whole point: it reads words
        self.assertEqual(still["hook_text_0_100"], changed["hook_text_0_100"])
        self.assertIn("measured, does not score", to_markdown(changed))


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
