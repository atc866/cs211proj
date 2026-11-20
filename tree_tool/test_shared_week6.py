"""Regression checks for importing scoped leads from shared Week 6."""
from pathlib import Path
import tempfile
import unittest

import export_evidence  # Selects the project's source_index before importing the adapter.
from shared_week6 import SharedWeek6, incompatible_event, occurrences, qualifier_paths


class SharedWeek6Tests(unittest.TestCase):
    def test_join_preserves_candidate_and_source_identity(self):
        clauses = {
            "nr": {"specification": "TS 38.331", "version": "19.3.0", "number": "5.5.4.2"},
            "nas": {"specification": "TS 24.501", "version": "19.8.0", "number": "5.5.4.2"},
        }
        with tempfile.TemporaryDirectory() as folder:
            summary = Path(folder) / "summary.csv"
            summary.write_text(
                "candidate_id,structure,parameter,direct_usage_clauses,incoming_reference_clauses,external_reference_numbers\n"
                "test,EventTriggerConfig,hysteresis,5.5.4.2,,\n", encoding="utf-8")
            shared = SharedWeek6(summary, clauses)
            pack = {"structure": "EventTriggerConfig", "path": "eventId.eventA1.hysteresis"}
            row, status = shared.joined("test", pack)
            self.assertEqual(status, "matched")
            self.assertEqual(shared.resolve(row, "5.5.4.2"), "nr")
            self.assertEqual(shared.joined("test", {**pack, "structure": "other"})[1],
                             "candidate_identity_mismatch")

    def test_repeated_name_needs_a_distinguishing_context(self):
        shared = ((), "EventTriggerConfig", (("enclosing", "EventTriggerConfig", 1),))
        a1 = ((), "eventA1", (("enclosing", "eventA1", 2),))
        a2 = ((), "eventA2", (("enclosing", "eventA2", 3),))
        contexts = {"first": {"eventtriggerconfig": shared, "eventa1": a1},
                    "second": {"eventtriggerconfig": shared, "eventa2": a2}}
        self.assertEqual(qualifier_paths("first", contexts, contexts.get, "hysteresis in EventTriggerConfig"), [])
        self.assertEqual(qualifier_paths("first", contexts, contexts.get, "hysteresis in eventA1"),
                         [("eventA1", a1[2])])
        self.assertTrue(incompatible_event("eventId.eventA1.hysteresis", "Event A2 (Example)"))
        self.assertFalse(incompatible_event("eventId.eventA1.hysteresis", "Event A1 (Example)"))

    def test_snapshot_mismatch_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            import json
            packs = Path(folder) / "packs.jsonl"
            packs.write_text(json.dumps({"clause_sha256": "different"}) + "\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "different spec snapshots"):
                SharedWeek6(packs, {}, "current")

    def test_stale_offsets_are_rechecked_against_the_local_text(self):
        text = "other-hysteresis\nHys is the hysteresis parameter."
        self.assertEqual(occurrences(text, "hysteresis", [(0, 10)]), (2,))
