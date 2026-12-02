# Rubric changes from the calibration

Use the worker rubric and result schema in [RUN.md](RUN.md) with the
following additions. Recheck the borderline cases before expanding to a
fresh 100-row wave.

- Identify the procedure and who is using the exact field. If the sender
  fills an outbound field with a preference, measurement, status, or
  resource identifier, that establishes a functional primary role for the
  field in that reporting procedure. A predicted recipient reaction is
  insufficient evidence of an operational role.
- Selecting which resource an existing action operates on is normally
  functional. For an operational role, cite a branch or definition showing
  that the field determines whether, when, or how an action is performed,
  or how state changes. Cite both the condition and what follows it.
- When an incoming field both carries configuration and gates a separate
  action in the cited receiving procedure, make the gating role primary for
  that procedure and describe the configuration separately. When a report
  field is filled with information and then used to decide whether to
  include another field, record the report content as primary and the
  explicit decision as secondary.
- Before leaving any secondary category blank, scan the provided procedure
  excerpt for a distinct use such as a value or presence test, a state
  transition, or configuration content that the procedure expressly uses.
  Use a separate rationale and quote that supports that use.
- For a named event or message, prefer the excerpt for that exact event or
  message when it establishes the action. A shared ASN.1 type description
  can explain a component without proving what the enclosing event triggers.

Use Python's `json.dump` to serialize results and validate your own output
against the supplied candidate IDs and source quotes before reporting completion.
