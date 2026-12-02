"""Regression checks for scoped names and complete numbered branches."""
from types import SimpleNamespace
import unittest

from export_evidence import Span
from procedure_branches import ProcedureBranches, action_branches, ancestors, clause_steps


class ProcedureBranchTests(unittest.TestCase):
    def test_branch_includes_ancestors_and_action_but_not_adjacent_member(self):
        steps = clause_steps("procedure", [
            "1> if the message includes config:",
            "2> if the config is set to setup:",
            "3> if config includes first-member:",
            "4> perform the first procedure as specified in clause 5.1;",
            "3> if config includes second-member:",
            "4> perform the second procedure;",
            "2> else:",
            "3> perform the release procedure;",
        ])
        child = list(action_branches(steps[2], (*ancestors(steps[2]), steps[2])))
        self.assertEqual([[s.span.start for s in (*conditions, *actions)]
                          for conditions, actions in child], [[1, 2, 3, 4]])
        parent = list(action_branches(steps[0], (steps[0],)))
        self.assertEqual([[s.span.start for s in (*conditions, *actions)]
                          for conditions, actions in parent],
                         [[1, 2, 3, 4], [1, 2, 5, 6], [1, 7, 8]])
        self.assertEqual(steps[6].otherwise_of, steps[1].span)

    def test_release_suffix_match_requires_unique_scope(self):
        declarations = [
            "Alpha ::= SEQUENCE {",
            "mode-Setting-r19 INTEGER OPTIONAL",
            "Beta ::= SEQUENCE {",
            "mode-Setting-r20 INTEGER OPTIONAL",
        ]
        procedure = [
            "1> if Alpha includes mode-Setting:",
            "2> perform the Alpha action;",
            "1> if the Parent message includes mode-Setting:",
            "2> perform the unspecified action;",
        ]
        spec = "TS example"
        spans = [Span("definition", i, i) for i in range(1, 5)]
        source = SimpleNamespace(
            clauses={"definition": {"specification": spec, "clause_num": "6.3"},
                     "procedure": {"specification": spec, "clause_num": "5.1"}},
            definitions={(spec, "Alpha"): [SimpleNamespace(span=spans[0], entry="Parent")],
                         (spec, "Beta"): [SimpleNamespace(span=spans[2], entry="Parent")]},
            lines={"definition": declarations, "procedure": procedure},
            quote=lambda span: declarations[span.start - 1],
        )
        nodes = {
            "a": {"kind": "type", "label": "Alpha", "declaration": 0},
            "a_field": {"kind": "field", "label": "Alpha / mode-Setting-r19",
                        "declaration": 1, "edges": []},
            "b": {"kind": "type", "label": "Beta", "declaration": 2},
            "b_field": {"kind": "field", "label": "Beta / mode-Setting-r20",
                        "declaration": 3, "edges": []},
        }
        index = ProcedureBranches(nodes, {"a_field": ("a", 1), "b_field": ("b", 3)},
                                  source, spans.__getitem__)
        self.assertEqual([match.span.start for match in index.matches["a_field"]], [1])
        self.assertEqual(index.matches["b_field"], [])
        self.assertEqual(index.leads["a_field"], [(Span("procedure", 3, 3), "mode-Setting")])
        self.assertEqual(index.leads["b_field"], index.leads["a_field"])



class ProcedureEvidenceTests(unittest.TestCase):
    def test_container_match_keeps_the_matching_action_and_parent(self):
        from procedure_evidence import numbered_branches, pack_procedures

        procedure = [
            "1> consider the frequency of interest if these conditions are met:",
            "2> the supportedBandCombinationList in UE-NR-Capability includes the frequency;",
        ]
        spans = [Span("procedure", 1, 1), Span("procedure", 2, 2),
                 Span("declaration", 10, 10), Span("declaration", 20, 20)]
        annotations = {
            "0": ["enclosing procedure step", "Numbered parent step for line 2"],
            "1": ["entry context", "Exact mention of UE-NR-Capability"],
            "2": ["structural link", "Phy-Parameters → Phy-ParametersFRX-Diff (field type: phy-ParametersFRX-Diff)"],
            "3": ["structural link", "UE-NR-Capability → Phy-Parameters (field type: phy-Parameters)"],
        }
        pack = {"structure": "Phy-ParametersFRX-Diff", "path": "maxLayersMIMO-Adaptation-r16",
                "evidence": [(0, 0), (1, 1), (2, 2), (3, 3)]}
        source = SimpleNamespace(clauses={"procedure": {"clause_num": "5.9.4.3"}})
        match, = pack_procedures(pack, annotations, spans.__getitem__, source)
        self.assertEqual((match.kind, match.subject), ("enclosing_structure", "UE-NR-Capability"))
        self.assertEqual([link[1] for link in match.route], ["Phy-Parameters", "UE-NR-Capability"])
        index = {("procedure", s.span.start): s for s in clause_steps("procedure", procedure)}
        steps, = numbered_branches(index, match)
        self.assertEqual([(span.start, role) for span, role, _ in steps],
                         [(1, "enclosing step"), (2, "matched step")])




    def test_numbered_branch_keeps_or_guards_action_and_note(self):
        from procedure_evidence import ProcedureMatch, numbered_branches

        steps = clause_steps("procedure", [
            "1> if the first condition applies; or",
            "1> if the second condition applies:",
            "2> perform the action;",
            "NOTE: This action is conditional.",
            "1> if the unrelated condition applies:",
            "2> perform an unrelated action;",
        ])
        index = {("procedure", step.span.start): step for step in steps}
        match = ProcedureMatch(Span("procedure", 1, 1), "field", "selected_field", "match", "tree")
        rows, = numbered_branches(index, match)
        self.assertEqual([(span.start, role) for span, role, _ in rows],
                         [(1, "matched step"), (2, "condition"), (3, "action"), (4, "note")])

