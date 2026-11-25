# Week 9 — 5G specification review

This folder contains the CS211 review of 5G radio resource control fields
defined in TS 38.331 v19.3.0. Start with a field to see what it means, where
the specification uses it, and how reviewers classified it.

## Look up a field and its evidence

1. Open the [field catalog](output/weakness_analysis/procedure_packets/field_catalog.csv).
   Search by field name and check the enclosing structure, since the same
   name can appear in several messages. Note the `candidate_id` and source batch.
2. Open that batch in [classification_batches](output/classification_batches)
   for the declaration, field description, and linked procedure passages.
   Find the same `candidate_id` in the matching `results/` CSV to see the
   classification, rationale, and source references.
3. Use the [field-to-procedure index](output/weakness_analysis/procedure_packets/field_procedure_index.csv)
   to find the clauses directly linked to the field.

## How the fields were classified

A **functional** field describes what a procedure uses or provides, such as
which signal to measure. An **operational** field controls how the procedure
runs, such as when to send a report. A field can have both roles when the
specification shows two distinct uses.

- [classification_pilot/](output/classification_pilot) records how the team
  tested the rubric. It contains an initial 100-field run, two smaller
  calibration rounds where reviewers classified the same fields independently,
  and a second 100-field run with a 16-case spot check.
- [classification_batches/](output/classification_batches) contains the full
  run of 2,617 fields across 105 batches. Each input batch has a matching
  results file. The audit CSV lists classifications flagged for follow-up.

## What the weakness pilot reviewed/Results of weakness analysis on two procedures

**Measurement reporting** is how a phone or other device tells the network
what radio signals it can see and how strong or clear they are. The network
configures what to measure and when to send a report. For example, a phone
can report that a nearby cell has become stronger so the network can decide
whether to move the connection. The pilot checked whether the rules for
triggering a report and choosing its contents work together.
[Measurement reporting input (473 rows)](output/weakness_analysis/measurement_reporting.csv)

**Beam failure recovery** is how a device tries to restore its radio link
when the directional signal it relies on becomes unusable. The device
checks for a usable replacement beam and uses the available access resources
to signal the network. The pilot checked which beams qualify, which resources
the device can use, and what happens when a dedicated recovery resource is
unavailable.
[Beam failure recovery input (95 rows)](output/weakness_analysis/beam_failure_recovery.csv)

The reviewers looked for rules that conflict, wording that permits different
outcomes, and fields or steps that duplicate an existing function. The verified
results give the scenario, cited clauses, verdict, and reason for each claim.
[Codex results](output/weakness_analysis/pilot_results/verified_findings.csv) |
[Gemini results](output/weakness_analysis/pilot_results/gemini_verifiedfindings.csv)

## Browse by procedure

If you start with a clause instead of a field, use the
[procedure coverage index](output/weakness_analysis/procedure_packets/coverage.csv).
Each packet brings together the clause text, directly linked fields, and
possible connections that need checking. This is the same evidence organized
around the procedure so you can read the fields alongside the rules that use them.


# Link for complete folder
github cant store all the large files so heres the complete folder
https://drive.google.com/drive/folders/1CPo50trspBL8f7Nopnx9MRrcFcjIxyzo?usp=sharing


