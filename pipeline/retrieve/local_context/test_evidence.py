"""Regression checks for scope, procedural context, and reference resolution."""
from contextlib import closing
import sqlite3
import unittest

from evidence import PackBuilder, export_pack, write_database
from source_index import SourceIndex, Span

RRC = "TS 38.331"
NAS = "TS 24.501"


def clause(number, text, spec=RRC, version="19.3.0"):
    return {"clause_num": number, "clause_title": "Test clause", "specification": spec,
            "version": version, "text": text, "status": "active"}


def fixture():
    return {
        "6.2.2@1": clause("6.2.2", """– MessageA
-- ASN1START
MessageA ::= SEQUENCE {
selection-r16 SelectionList-r16 OPTIONAL, -- Cond Enabled
carrier-r17 INTEGER
}
SelectionList-r16 ::= SEQUENCE (SIZE (1..8)) OF Target-r16
Target-r16 ::= SEQUENCE {
choice-r16 CHOICE {
carrier-r16 ARFCN-ValueNR,
spare NULL
}
}
-- ASN1STOP
MessageA field descriptions
carrier
This label is shared by different fields in the entry.
selection
This list carries affected frequencies.
Conditional Presence | Explanation
Enabled | Include when configured:
- only after the network request.
Other | Do not include this adjacent row."""),
        "6.3.2@1": clause("6.3.2", """– Other
-- ASN1START
Other ::= SEQUENCE {
carrier-r16 ARFCN-ValueNR
}
-- ASN1STOP
Other field descriptions
carrier-r16
This text belongs to Other.
– ARFCN-ValueNR
The IE ARFCN-ValueNR indicates a carrier number.
-- ASN1START
ARFCN-ValueNR ::= INTEGER (0..100)
-- ASN1STOP"""),
        "5.1@1": clause("5.1", """1> if the UE is configured:
2> populate selection for each affected frequency;
2> set the carrier within choice;
2> see clause 5.2 of TS 24.501 [23] when processing selection;"""),
        "5.3@1": clause("5.3", "See clause 5.1 for the reporting procedure."),
        "nas:5.2@1": clause("5.2", "NAS condition.", NAS, "19.8.0"),
        "nas:5.2@2": clause("5.2", "Second heading with same number.", NAS, "19.8.0"),
        "nas:5.4@1": clause("5.4", "This clause is in NAS only.", NAS, "19.8.0"),
        "2@1": clause("2", '[23] 3GPP TS 24.501: "NAS".'),
    }


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.clauses = fixture()
        self.index = SourceIndex(self.clauses, RRC)
        self.builder = PackBuilder(self.index)
        self.candidate = {
            "candidate_id": "example", "structure": "Target-r16", "field": "carrier-r16",
            "field_path": "choice-r16.carrier-r16", "datatype": "ARFCN-ValueNR",
            "status": "structural definition match found",
            "hits": [{"clause_id": "6.2.2@1", "lines": [10], "declaration_lines": [10]},
                     {"clause_id": "6.3.2@1", "lines": [4, 8], "declaration_lines": []}],
        }

    def exported(self, candidate):
        pack = self.builder.build(candidate)
        with closing(sqlite3.connect(":memory:")) as db:
            write_database(db, self.clauses, self.builder, [pack], {})
            return export_pack(db, candidate["candidate_id"])

    def test_nested_field_links_and_scope(self):
        pack = self.exported(self.candidate)
        passages = pack["passages"]
        self.assertTrue(pack["coverage"]["declaration"])
        self.assertFalse(pack["coverage"]["description"])
        self.assertTrue(any(p["role"] == "name-only lead" and "Other" in p["basis"] for p in passages))
        self.assertTrue(any(p["role"] == "structural link" and "SelectionList-r16 → Target-r16" in p["basis"] for p in passages))
        self.assertTrue(any(p["role"] == "qualified field mention" and "within choice" in p["text"] for p in passages))
        self.assertTrue(any(p["role"] == "linked field context" and "only after the network request" in p["text"] for p in passages))
        self.assertTrue(any(p["role"] == "enclosing procedure step" and "if the UE is configured" in p["text"] for p in passages))
        self.assertTrue(any(r["direction"] == "incoming" and r["target"] == "5.1" for r in pack["references"]))
        self.assertTrue(any(r["status"] == "duplicate clause number" and r["specification"] == NAS for r in pack["references"]))
        for p in passages:
            lines = self.clauses[p["clause_id"]]["text"].split("\n")
            self.assertEqual(p["text"], "\n".join(lines[p["start_line"] - 1:p["end_line"]]))

    def test_name_only_hit_does_not_confirm_identity(self):
        candidate = dict(self.candidate, structure="Missing",
                         hits=[{"clause_id": "6.3.2@1", "lines": [4, 8], "declaration_lines": []}])
        pack = self.builder.build(candidate)
        self.assertFalse(pack["coverage"]["declaration"])
        self.assertIn("field identity unresolved", pack["issues"])
        self.assertTrue(all(self.builder.annotations[annotation][0] in {"name-only lead", "lookup lead"}
                            for _, annotation in pack["items"]))

    def test_scope_and_external_version_resolution(self):
        for text, spec, target, status in (
            ("See clause 5.4 of TS 24.501 [23].", NAS, "5.4", "resolved"),
            ("See clause 5.4 of TS 24.501 v19.9.0.", NAS, "5.4 (v19.9.0)", "cited version unavailable"),
            ("Perform as specified in 5.1 using the identity defined in TS 24.501 [23].",
             RRC, "5.1", "resolved"),
            ("Follow TS 38.321 [3], clause 5.1.", "TS 38.321", "5.1", "source unavailable"),
            ("See clauses 5.1 and 5.3.", RRC, "5.3", "resolved"),
        ):
            with self.subTest(text=text):
                found = self.index.find_references(RRC, text)
                self.assertIn((spec, target, status), {(link.spec, link.target, link.status) for link in found})

    def test_adjacent_descriptions_and_conditions_stay_separate(self):
        hit = self.index.field_hits[RRC, "selection-r16"][0]
        owner, field = hit
        descriptions = self.index.descriptions[owner.span.clause, field["line"], owner.name, field["field_path"]]
        self.assertEqual(len(descriptions), 1)
        self.assertEqual(self.index.quote(descriptions[0]), "selection\nThis list carries affected frequencies.")
        conditions = self.index.conditions["6.2.2@1", "MessageA", "Enabled"]
        self.assertEqual(len(conditions), 1)
        self.assertIn("only after the network request", self.index.quote(conditions[0]))
        self.assertNotIn("Other", self.index.quote(conditions[0]))


if __name__ == "__main__":
    unittest.main()
