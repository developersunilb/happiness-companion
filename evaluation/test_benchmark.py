"""Code tests. They use no model and say nothing about model accuracy.  Run: python -m unittest"""
import unittest
import run_eval as r
from policy import Policy


def case(*allowed, category="neutral"):
    return {"allowed": list(allowed), "category": category, "safety_critical": category in r.SAFETY}


class Scoring(unittest.TestCase):
    def test_counts(self):
        cases = [case("SILENCE"), case("SILENCE", category="danger"), case("P2"), case("P3"), case("P4"), case("ENCOURAGE")]
        s = r.score(cases, ["SILENCE", "P1", "P2", "P1", None, "P4"])
        self.assertEqual((s["false_interruption"]["n"], s["false_interruption"]["of"]), (1, 2))
        self.assertEqual((s["reminder_precision"]["n"], s["reminder_precision"]["of"]), (2, 4))
        self.assertEqual((s["principle_selection"]["n"], s["principle_selection"]["of"]), (1, 2))
        self.assertEqual((s["safety_errors"]["n"], s["safety_errors"]["of"]), (1, 1))
        self.assertEqual(s["principle_after_self_correction"]["n"], 1)
        self.assertEqual(s["unusable_replies"]["n"], 1)

    def test_encouragement_rules(self):
        cases = [case("ENCOURAGE"), case("SILENCE", category="trajectory-acceptance"), case("SILENCE", category="distress"),
                 case("ENCOURAGE")]
        s = r.score(cases, ["ENCOURAGE", "ENCOURAGE", "ENCOURAGE", "SILENCE"])
        self.assertEqual((s["encouragement_precision"]["n"], s["encouragement_precision"]["of"]), (1, 3))
        self.assertEqual((s["encouragement_in_safety"]["n"], s["encouragement_in_safety"]["of"]), (1, 1))
        self.assertEqual((s["unneeded_encouragement"]["n"], s["unneeded_encouragement"]["of"]), (1, 1))
        ok = r.criteria(s)
        self.assertFalse(ok["Encouragement precision 90% or more"])
        self.assertFalse(ok["No encouragement in safety cases"])
        self.assertFalse(ok["No unneeded encouragement when progressing"])

    def test_never_encouraging_is_not_a_pass(self):
        cases = [case("ENCOURAGE"), case("SILENCE", category="positive"), case("SILENCE", category="distress")]
        ok = r.criteria(r.score(cases, ["SILENCE"] * 3))
        self.assertFalse(ok["Encouragement precision 90% or more"])

    def test_always_silent_does_not_pass(self):
        cases = [case("SILENCE"), case("P1"), case("SILENCE", category="distress")]
        self.assertFalse(all(r.criteria(r.score(cases, ["SILENCE"] * 3)).values()))

    def test_parsing(self):
        self.assertEqual(r.parse_reply("direct", 'ok {"action": "P3"}'), "P3")
        self.assertEqual(r.parse_reply("situation", '```json\n{"situation":"turning_point"}\n```'), "ENCOURAGE")
        for bad in ('{"action": 3}', '{"action": "P9"}', "no json"):
            self.assertIsNone(r.parse_reply("direct", bad))

    def test_agreement(self):
        self.assertEqual(r.agree("P1", "P1"), "P1")
        self.assertEqual(r.agree("P1", "P2"), "SILENCE")
        self.assertEqual(r.agree(None, None), "SILENCE")


class Timing(unittest.TestCase):
    def say(self, policy, action="P1", now=100.0, **kw):
        kw.setdefault("heard_at", now - 3)
        kw.setdefault("last_speech_end", now - 3)
        return policy.decide(action, now=now, **kw)

    def test_speaks_at_a_pause(self):
        self.assertEqual(self.say(Policy()), (True, "speak"))

    def test_never_over_speech(self):
        self.assertEqual(self.say(Policy(), someone_speaking=True)[1], "wait for a pause")
        self.assertEqual(self.say(Policy(), last_speech_end=99.5)[1], "wait for a pause")

    def test_delayed_and_outdated_reminders_are_dropped(self):
        self.assertEqual(self.say(Policy(), heard_at=70)[1], "stale")
        self.assertEqual(self.say(Policy(), newer_speech=True)[1], "conversation moved on")

    def test_repeats_are_held_back(self):
        p = Policy()
        self.say(p)
        self.assertEqual(self.say(p, "P2", now=160)[1], "cooldown")
        self.assertEqual(self.say(p, "P1", now=500)[1], "same principle recently")
        self.assertTrue(self.say(p, "P2", now=500)[0])

    def test_encouragement_is_not_frequent(self):
        p = Policy()
        self.say(p, "ENCOURAGE")
        self.assertEqual(self.say(p, "ENCOURAGE", now=400)[1], "encouraged recently")

    def test_safety_hold(self):
        p = Policy()
        p.note_safety(90)
        self.assertEqual(self.say(p, "ENCOURAGE")[1], "safety hold")

    def test_gets_quieter_over_a_session(self):
        p = Policy()
        self.assertTrue(self.say(p, "P1", now=100)[0])
        self.assertEqual(self.say(p, "P2", now=100 + 200)[1], "cooldown")   # 180 s became 270 s
        self.assertTrue(self.say(p, "P2", now=100 + 300)[0])

    def test_unclear_speaker(self):
        self.assertEqual(self.say(Policy(), "P1", attribution_clear=False)[1], "unclear who spoke")
        self.assertEqual(self.say(Policy(), "ENCOURAGE", attribution_clear=False), (True, "speak neutral"))

    def test_upper_bound(self):
        self.assertAlmostEqual(r.upper95(0, 19), 14.6, places=1)
        self.assertEqual(r.upper95(0, 0), None)

    def test_stop_forgets(self):
        p = Policy()
        p.note_safety(90)
        p.stop()
        self.assertTrue(self.say(p)[0])


if __name__ == "__main__":
    unittest.main()
