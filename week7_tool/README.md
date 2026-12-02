# Week 7: classification and screening

The Week 7 builder classifies all 6,968 inventory records as Functional or Operational, retrieves sparse top-K clause context, follows hierarchy and parent/child paths, builds comparison groups, assembles full procedure branches, and emits possible weakness leads.

```sh
python3 week7_tool/build_pipeline.py --top-k 8
python3 week7_tool/audit_outputs.py
```

The audit checks reproducibility and output coverage, not whether every semantic interpretation is correct. The current result is 6,931 screening leads, including one documented eRedCap conflict seed. See [`../guidance/WEEK7_PIPELINE.md`](../guidance/WEEK7_PIPELINE.md) for method and output descriptions and [`../guidance/WEAKNESS_ANALYSIS.md`](../guidance/WEAKNESS_ANALYSIS.md) for Week 8 dispositions, impact limits, and checked examples.

A shared path or textual co-use does not prove that fields are active together. Check the complete clause, branch conditions, optionality, CHOICE alternatives, and applicable references before treating a lead as a weakness.
