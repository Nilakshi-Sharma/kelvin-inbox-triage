"""Tests for the parts that would hurt most if wrong.

1. A customer is told a wrong date, or someone else's appointment.
2. A risky email (safety, legal, misconduct, ID numbers) gets a canned reply.
3. Personal ID numbers leak into anything we write out.

Run:  python -m unittest -v
"""

import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import triage  # noqa: E402

INBOX = json.loads((ROOT / "data" / "client-inbox.json").read_text(encoding="utf-8"))
TICKETS = {t["ticket"]: t for t in INBOX["open_tickets_export"]["tickets"]}
RESULTS = {r["id"]: r for r in triage.triage(INBOX)}
EXPECTED = {k: v for k, v in json.loads(
    (ROOT / "tests" / "expected_decisions.json").read_text(encoding="utf-8")).items()
    if not k.startswith("_")}


def make_inbox(body, subject="Status", tickets=None):
    """A one-email inbox for edge-case tests."""
    return {
        "inbox": [{"id": "x1", "received": "2026-12-11T10:00:00+05:30", "subject": subject, "body": body}],
        "open_tickets_export": {"exported_at": "2026-12-11T07:00:00+05:30",
                                "tickets": tickets if tickets is not None else INBOX["open_tickets_export"]["tickets"]}}


class AnswerKey(unittest.TestCase):
    def test_every_email_matches_the_hand_written_answer_key(self):
        self.assertEqual(set(RESULTS), set(EXPECTED), "every email must have an output")
        for mid, (decision, queue, _note) in EXPECTED.items():
            with self.subTest(mid):
                self.assertEqual((RESULTS[mid]["decision"], RESULTS[mid]["queue"]), (decision, queue))


class DraftsAreGrounded(unittest.TestCase):
    """A draft may only state what the ticket export says."""

    def test_each_draft_states_the_exact_date_and_slot_from_its_ticket(self):
        drafts = [r for r in RESULTS.values() if r["decision"] == triage.DRAFT_READY]
        self.assertTrue(drafts)
        for r in drafts:
            with self.subTest(r["id"]):
                self.assertEqual(len(r["tickets"]), 1)
                t = TICKETS[r["tickets"][0]]
                self.assertIn(t["ticket"], r["draft"])
                if t["visit_date"]:
                    self.assertIn(triage.fmt_date(date.fromisoformat(t["visit_date"])), r["draft"])
                    start, end = triage.fmt_slot(t["slot"])
                    self.assertIn(start, r["draft"])
                    self.assertIn(end, r["draft"])
                else:
                    self.assertIn("no visit date yet", r["draft"])
                self.assertEqual(triage.check_draft(r["draft"], r["subject"] + "\n" + r["body_redacted"], t), [])

    def test_incomplete_ticket_number_is_never_matched_to_a_real_ticket(self):
        r = RESULTS["m14"]  # "SR-4011" - could be SR-40112, SR-40118, ...
        self.assertEqual(r["tickets"], [])
        self.assertEqual(r["malformed_tickets"], ["SR-4011"])
        self.assertNotEqual(r["decision"], triage.DRAFT_READY)
        for real in ("SR-40112", "SR-40118"):
            self.assertNotIn(real, r["draft"])

    def test_unknown_ticket_gets_no_date(self):
        r = RESULTS["m21"]  # SR-40160 is not in the export
        self.assertEqual(r["decision"], triage.NEEDS_HUMAN)
        self.assertIsNone(r["draft"])

    def test_same_day_visit_is_not_answered_from_a_morning_snapshot(self):
        for mid in ("m01", "m07", "m15"):
            self.assertEqual(RESULTS[mid]["queue"], "Dispatch")
            self.assertEqual(RESULTS[mid]["priority"], "high")

    def test_lowercase_and_spaced_ticket_numbers_are_understood(self):
        self.assertEqual(triage.find_tickets("sr 40133 kab hoga"), (["SR-40133"], []))
        self.assertEqual(RESULTS["m24"]["language"], "hinglish")
        self.assertIn("Monday, 14 December 2026", RESULTS["m24"]["draft"])

    def test_guard_catches_a_draft_that_invents_a_ticket(self):
        bad = "Your service request SR-40112 is scheduled for Saturday, 12 December 2026."
        problems = triage.check_draft(bad, "SR-40099 status?", TICKETS["SR-40099"])
        self.assertTrue(any("SR-40112" in p for p in problems))


class RiskyEmailsGoToPeople(unittest.TestCase):
    def test_no_risk_signal_ever_gets_a_ready_draft(self):
        for r in RESULTS.values():
            if r["signals"] and r["decision"] != triage.NO_REPLY:
                with self.subTest(r["id"]):
                    self.assertEqual(r["decision"], triage.NEEDS_HUMAN)
                    self.assertEqual(r["priority"], "high")

    def test_risk_wins_even_when_the_email_also_asks_for_status(self):
        r = triage.triage(make_inbox("SR-40087 status please. Also the AC is giving off smoke."))[0]
        self.assertEqual((r["decision"], r["queue"]), (triage.NEEDS_HUMAN, "Safety"))

    def test_safety_email_is_never_told_the_product_is_safe(self):
        draft = RESULTS["m11"]["draft"].lower()
        self.assertIn("do not use", draft)
        self.assertNotIn("is safe", draft)


class PersonalDataDoesNotLeak(unittest.TestCase):
    def test_aadhaar_and_phone_numbers_appear_in_no_output_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            triage.write_outputs(list(RESULTS.values()), Path(tmp))
            for f in Path(tmp).iterdir():
                text = f.read_text(encoding="utf-8-sig")
                with self.subTest(f.name):
                    self.assertNotIn("4521 8890 1234", text)
                    self.assertNotIn("90000 11223", text)

    def test_unlabelled_aadhaar_number_is_still_caught(self):
        r = triage.triage(make_inbox("Here is my number 4521 8890 1234 for SR-40087"))[0]
        self.assertNotIn("4521", r["body_redacted"])
        self.assertEqual(r["queue"], "Privacy")


if __name__ == "__main__":
    unittest.main()
