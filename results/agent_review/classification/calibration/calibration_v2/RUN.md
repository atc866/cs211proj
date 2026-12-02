# Week 8 classification calibration

Give two independent workers the same `candidates.json` and this rubric.
Ask each worker to classify all 12 rows and write its own JSON array to
`results/luna_a.json` or `results/luna_b.json`. Assign GPT-6 Luna with high
reasoning effort. Give neither worker prior results or expected labels.

## Worker rubric

**Functional** fields identify or describe what a procedure operates on or
provides: objects, capabilities, resources, or information.

**Operational** fields directly control how a procedure executes, including
which action is taken, its triggering, sequencing, timing, repetition,
coordination, or termination, or how protocol state is created, updated,
or removed. Name the specific action, condition, or state change.

Judge the exact field, owner, and applicable procedure. Consider individual
fields within composite IEs. A UE preference that supplies information is
functional when the procedure fills or reports it. Changes that a recipient
might choose to make in response are insufficient to give it an operational
role. For add, modify, and release lists, use the spec's procedure to establish
what the field does. A name or suffix alone is insufficient evidence.

Choose the primary category for the field's most direct role in that
procedure. Assign a secondary category only when an additional role is
demonstrated by the evidence. Explain that role separately. A recipient
reading a field, or a list identifying the objects acted on, does not by
itself establish a second role.

Start with the row's declaration, purpose evidence, and field-specific
evidence. Use the provided procedure excerpts to resolve ambiguity and check
the exact branch or message. A type definition is sufficient when the
field-to-type link and context establish the exact field's role. Use
`insufficient_evidence` if the provided material still leaves the role
unclear, and explain what is missing. Use only the supplied material so both
workers receive the same evidence.

## Result format

Write a JSON array with one object per candidate. Use each of the following
keys in every object:

- `candidate_id`
- `primary_category` (`functional`, `operational`, or `insufficient_evidence`)
- `primary_rationale`
- `primary_source` (one exact key from that candidate's `sources`)
- `primary_quote` (an exact substring of that source's `text`)
- `secondary_category` (`functional`, `operational`, or null)
- `secondary_rationale`
- `secondary_source`
- `secondary_quote`

Each quote should be a full clause fragment or sentence that supports its
role. Retain the source's wording and whitespace. A quotation may span
multiple lines and may support both roles when they are explained separately.
Set all four secondary fields to null when the row has no evidenced secondary
role. For `insufficient_evidence`, both primary evidence fields can be null,
or they can cite the best available evidence if it helps explain the gap.

## Review

Run `python3 verify.py candidates.json results/luna_a.json results/luna_b.json`
from this folder to check IDs, schema and quotes, and write the comparison CSV.
Compare the classifications and explanations with the pre-run reference
decisions. Judge whether cited evidence supports the claimed role, including
which message or branch it applies to. Agreement is a consistency measure.
