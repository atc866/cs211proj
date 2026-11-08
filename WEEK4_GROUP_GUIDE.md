# Week 4 group workflow

## What you do

1. Use the default indexed set unless your group or instructor directs you to a
   different scope. The project README defines this as 899 rows.
2. Give one group member each of `week4_tool/work_packages/section_1.csv`,
   `section_2.csv`, and `section_3.csv`. Together they cover all 899 candidates
   exactly once and keep each containing structure together.
3. Each member gives their CSV and the same
   `week4_tool/work_packages/PROMPT.md` to an AI agent. Ask it for one result row
   per candidate in CSV form.
4. The member checks each answer against the source clause in
   `week5_tool/output/lookup.html`. Keep `Unresolved` when there is not enough
   evidence. An agent's answer is a draft until this check is done.
5. Return a CSV with these columns from the shared prompt:
   `candidate_id, structure, parameter, purpose, procedure, primary_category,
   secondary_role, rationale, comparison_group, evidence_quote, source_location,
   review_status, unresolved_question`.
   After checking the evidence, set each row's status to `Reviewed` or
   `Unresolved`; for an unresolved row set category to `Unresolved`. A
   reviewed row must have an exact evidence quote; an unresolved row may leave
   the quote blank but must explain the missing or conflicting evidence.
6. Validate the returned CSV first (this does not write anything):

   ```sh
   python3 week4_tool/import_group_review.py --section 1 --results member1.csv
   ```

7. After a person has checked the whole section, import it:

   ```sh
   python3 week4_tool/import_group_review.py --section 1 --results member1.csv --apply
   ```

   Replace `1` and `member1.csv` for the other sections. The importer checks for
   missing, extra, or duplicate IDs, requires evidence and rationale, refuses
   draft-only statuses, and makes a timestamped backup of `my_review.csv`.

## Drafts already prepared

`week4_tool/output/assisted_drafts.csv` contains 54 unreviewed first-pass
suggestions. Treat them as proposals and verify them. They are not yet in
`my_review.csv`; the rest of the indexed set still needs classification work.

## Important distinction

Functional parameters describe the objects, capabilities, resources, or
information a function uses or provides. Operational parameters control how
protocol actions run, including timing, triggers, sequence, coordination, and
state changes. Classify each field by its direct role in the procedure, not by
its name alone. A parameter can serve both roles; explain the secondary role.
