"""Regression checks for the supplied TS 38.331 source snapshot."""
import unittest

from rebuild_38331_snapshot import DEFAULT_DOCX, parse_docx


SIDELINK = {
    "5.8.9.1a.1.1", "5.8.9.1a.1.2", "5.8.9.1a.2.1", "5.8.9.1a.2.2",
    "5.8.9.1b.1.2", "5.8.9.1b.2.2",
}


class SnapshotTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.clauses = {row["clause_num"]: row for row in parse_docx(DEFAULT_DOCX)}

    def test_preserves_twelve_expressions_and_a1(self):
        expected = {
            "5.5.4.2": ["Ms-Hys>Thresh", "Ms+Hys<Thresh"],
            "5.5.4.11": ["Ms-Hys>Thresh", "Ms+Hys<Thresh"],
            "5.5.4.12": ["Ms+Hys<Thresh", "Ms-Hys>Thresh"],
            "5.5.4.15": ["Ml1-Hys>Thresh1", "Ml2+Hys<Thresh2", "Ml1+Hys<Thresh1", "Ml2-Hys>Thresh2"],
            "5.5.4.15a": ["Ml1-Hys>Thresh1", "Ml2+Hys<Thresh2", "Ml1+Hys<Thresh1", "Ml2-Hys>Thresh2"],
        }
        for number, expressions in expected.items():
            with self.subTest(clause=number):
                row = self.clauses[number]
                lines = row["text"].splitlines()
                actual = [lines[b["start_line"] - 1].replace(" ", "").replace("–", "-")
                          for b in row["source_blocks"] if b["kind"] == "equation"]
                self.assertEqual(actual, expressions)
                self.assertFalse(any(b["kind"] == "unrecovered_equation" for b in row["source_blocks"]))

    def test_sidelink_headings_are_not_left_in_parent_text(self):
        for number in SIDELINK:
            with self.subTest(clause=number):
                self.assertTrue(self.clauses[number]["clause_title"].startswith("Sidelink"))
                self.assertNotIn(number + " " + self.clauses[number]["clause_title"],
                                 self.clauses[number.rsplit(".", 1)[0]]["text"])
        self.assertNotIn("Sidelink Carrier Release Operation", self.clauses["5.8.9.1b.1.1"]["text"])

    def test_table_rows_have_independent_source_ranges(self):
        row = self.clauses["6.3.2"]
        labels = {(b["owner"], b["label"]): b for b in row["source_blocks"]
                  if b["kind"] == "table_row" and b["label"]}
        meas = labels["MeasResults", "measId"]
        sibling = labels["MeasResults", "measQuantityResults"]
        self.assertLess(meas["end_line"], sibling["start_line"])
        prediction = labels["CSI-ReportConfig", "associatedIdForChannelPrediction"]
        text = row["text"].splitlines()[prediction["start_line"]-1:prediction["end_line"]]
        self.assertEqual(text, ["associatedIdForChannelPrediction",
                                "Indicates the associated ID for resourcesForChannelPrediction."])
