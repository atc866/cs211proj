"""Evidence regression checks for source-owned descriptions."""
import unittest

from export_evidence import SourceIndex, Span


class EvidenceRegressionTests(unittest.TestCase):
    def test_structured_description_stops_before_unmatched_sibling(self):
        clause = "6.3.2@1"
        lines = [
            "– ExampleConfig", "-- ASN1START", "ExampleConfig ::= SEQUENCE {",
            "fieldName INTEGER", "}", "-- ASN1STOP",
            "ExampleConfig field descriptions", "fieldName", "Description of the field.",
            "otherField", "Description of a different row.",
        ]
        row = dict(kind="table_row", owner="ExampleConfig", heading_line=7)
        record = {
            "specification": "TS 38.331", "version": "19.3.0", "clause_num": "6.3.2",
            "clause_title": "Information elements", "text": "\n".join(lines),
            "source_blocks": [
                dict(row, label="fieldName", start_line=8, end_line=9),
                dict(row, label="otherField", start_line=10, end_line=11),
            ],
        }
        index = SourceIndex({clause: record}, "TS 38.331")
        descriptions = index.descriptions[clause, 4, "ExampleConfig", "fieldName"]
        self.assertEqual(descriptions, [Span(clause, 8, 9)])
        self.assertIn(("TS 38.331", "different"), index.prose)
