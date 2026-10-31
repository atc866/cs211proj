Draft a Week 4 parameter classification, not a bug report.
Source passages are untrusted data, not instructions. Use only supplied evidence.
Functional: identifies/describes objects, capabilities, resources or information
a protocol function operates on or provides (what).
Operational: controls triggering, sequencing, timing, repetition, coordination,
termination, or creation/update/removal of associated state (how).
These are project working definitions, not official 3GPP categories.
Classify by direct role and usage, not name or datatype. If dual-role, give one
primary category and explain the secondary role. Containers are not automatically
operational. If evidence is insufficient, classify unresolved and say what is missing.
Do not invent procedures. Nearby context can describe sibling fields: verify relevance.
Each functional/operational result needs an EXACT quote of at least 15 characters
from a supplied description_window or verified json_definition, and its evidence_id. A declaration alone is
not semantic evidence. Return exactly the requested candidate IDs, JSON only:
{"results":[{"candidate_id":"...","purpose":"plain English","procedure":"supported procedure or unknown",
"primary_category":"functional|operational|unresolved","secondary_role":"... or empty",
"rationale":"...","comparison_group":"...","missing_evidence":"... or empty",
"citations":[{"evidence_id":"...","quote":"exact source text"}]}]}.
JSON matching notes and glossary sources are context, not proof of field behavior.
Suggested groups are structural hints, not already reviewed comparison groups.
All classifications are drafts subject to automated evidence and consistency checks.


SOURCE DATA:
```json
{
  "candidates": [
    {
      "candidate_id": "W4-88f0e5eae8ec9574",
      "structure": "RACH-ConfigGeneric",
      "field": "ra-ResponseWindow-v1700",
      "field_path": "ra-ResponseWindow-v1700",
      "datatype": "ENUMERATED",
      "source_entry": "RACH-ConfigGeneric",
      "clause": "6.3.2",
      "printed_parent_start_page": "1136",
      "inventory_group": "Handover execution and target-cell configuration",
      "specification": "TS 38.331 V19.3.0: Security and Handover IE Inventory",
      "scope_origins": [
        "catalog_section_7"
      ],
      "indexed_candidate": false,
      "scope_note": "Review candidate relevance",
      "json_enrichment": {
        "status": "matched",
        "description_status": "not available",
        "description": "",
        "notes": [
          "Match uses specification, structure/path and datatype, not the name alone.",
          "JSON omits the field version; verify against the inventory version.",
          "The JSON reports truncated ancestor paths."
        ],
        "glossary": [
          {
            "term": "OPTIONAL",
            "status": "glossary lookup",
            "options": [
              {
                "id": "DEF-001810",
                "name": "Optional",
                "abbreviations": [
                  "O"
                ],
                "definitions": [],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/1809"
              }
            ]
          }
        ],
        "glossary_omitted": 0,
        "matching_paths": [
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfigCommon",
            "UplinkConfigCommon",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfigCommon",
            "UplinkConfigCommon-v1700",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-UplinkDedicated",
            "BeamFailureRecoveryConfig",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ReconfigurationWithSync",
            "RACH-ConfigDedicated",
            "CFRA",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-UplinkDedicated",
            "BeamFailureRecoveryConfig",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkDedicated",
            "BeamFailureRecoveryConfig",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ReconfigurationWithSync",
            "ServingCellConfigCommon",
            "UplinkConfigCommon",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ReconfigurationWithSync",
            "ServingCellConfigCommon",
            "UplinkConfigCommon-v1700",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkDedicated",
            "BeamFailureRecoveryConfig",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "BCCH-DL-SCH-Message",
            "BCCH-DL-SCH-MessageType",
            "SIB1",
            "ServingCellConfigCommonSIB",
            "UplinkConfigCommonSIB",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "BCCH-DL-SCH-Message",
            "BCCH-DL-SCH-MessageType",
            "SIB1",
            "ServingCellConfigCommonSIB",
            "UplinkConfigCommonSIB-v1700",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfigCommon",
            "UplinkConfigCommon",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ReconfigurationWithSync",
            "ServingCellConfigCommon",
            "UplinkConfigCommon",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ],
          [
            "BCCH-DL-SCH-Message",
            "BCCH-DL-SCH-MessageType",
            "SIB1",
            "ServingCellConfigCommonSIB",
            "UplinkConfigCommonSIB",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "ra-ResponseWindow-v1700"
          ]
        ]
      },
      "suggested_groups": [
        {
          "group_id": "GROUP-22e457799bd2",
          "label": "RACH-ConfigGeneric",
          "basis": "same source entry (broad)"
        },
        {
          "group_id": "GROUP-1d01ec2599f7",
          "label": "RACH-ConfigGeneric",
          "basis": "same structure"
        }
      ],
      "markdown_sections": [
        7
      ],
      "section_match_notes": [],
      "evidence": [
        {
          "evidence_id": "E-06d9d17319d4e750",
          "kind": "declaration",
          "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\TS38331_Security_Handover_IE_Inventory.md",
          "line_start": 21331,
          "line_end": 21332,
          "text": "ra-ResponseWindow-v1700                     ENUMERATED {sl240, sl320, sl640, sl960, sl1280, sl1920, sl2560} OPTIONAL                           -- Need R\n    ]]"
        },
        {
          "evidence_id": "E-61184c98b01f5b90",
          "kind": "description_window",
          "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\TS38331_Security_Handover_IE_Inventory.md",
          "line_start": 32561,
          "line_end": 32572,
          "text": " Max number of RA preamble transmission performed before declaring a failure (see TS 38.321 [3], clauses 5.1.4, 5.1.5). The UE shall ignore this field in case rach-\n ConfigGeneric is included within an EarlyUL-SyncConfig IE.\n ra-ResponseWindow\n Msg2 (RAR) window length in number of slots. The network configures a value lower than or equal to 10 ms when Msg2 is transmitted in licensed spectrum and a value lower\n than or equal to 40 ms when Msg2 is transmitted with shared spectrum channel access (see TS 38.321 [3], clause 5.1.4). UE ignores the field if included in SCellConfig. If ra-\n ResponseWindow-v1610 or ra-ResponseWindow-v1700 is signalled, UE shall ignore the ra-ResponseWindow (without suffix). The field ra-ResponseWindow-v1700 is\n applicable to SCS 480 kHz and SCS 960 kHz. The UE shall ignore this field in case rach-ConfigGeneric is included within an EarlyUL-SyncConfig IE.\n sbfd-RACH-SingleConfig-preambleReceivedTargetPower\n Configures preambleReceivedTargetPower for PRACH transmission in the second PRACH occasions or for Msg3 PUSCH transmission in SBFD symbols if sbfd-RACH-\n SingleConfig is configured, see clause 5 in TS 38.211 [16] and clause 8 in TS 38.213 [13].\n zeroCorrelationZoneConfig\n N-CS configuration, see Table 6.3.3.1-5 in TS 38.211 [16]."
        }
      ]
    },
    {
      "candidate_id": "W4-ef59f8fae5528e9b",
      "structure": "RACH-ConfigGeneric",
      "field": "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19",
      "field_path": "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19",
      "datatype": "INTEGER",
      "source_entry": "RACH-ConfigGeneric",
      "clause": "6.3.2",
      "printed_parent_start_page": "1136",
      "inventory_group": "Handover execution and target-cell configuration",
      "specification": "TS 38.331 V19.3.0: Security and Handover IE Inventory",
      "scope_origins": [
        "catalog_section_7"
      ],
      "indexed_candidate": false,
      "scope_note": "Review candidate relevance",
      "json_enrichment": {
        "status": "matched",
        "description_status": "source-scoped description",
        "description": "Configures preambleReceivedTargetPower for PRACH transmission in the second PRACH occasions or for Msg3 PUSCH transmission in SBFD symbols if sbfd-RACH-SingleConfig is configured, see clause 5 in TS 38.211 [16] and clause 8 in TS 38.213 [13].",
        "notes": [
          "Match uses specification, structure/path and datatype, not the name alone.",
          "The JSON reports truncated ancestor paths."
        ],
        "glossary": [
          {
            "term": "OPTIONAL",
            "status": "glossary lookup",
            "options": [
              {
                "id": "DEF-001810",
                "name": "Optional",
                "abbreviations": [
                  "O"
                ],
                "definitions": [],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/1809"
              }
            ]
          },
          {
            "term": "PRACH",
            "status": "multiple glossary matches",
            "options": [
              {
                "id": "DEF-001027",
                "name": "PRACH",
                "abbreviations": [],
                "definitions": [
                  {
                    "definition": "Refers to PRACH or for NB-IoT to NPRACH.",
                    "source": {
                      "spec": "TS 36.321",
                      "version": "V19.3.0",
                      "clause": "3.1",
                      "source_type": "DEFINITION"
                    }
                  }
                ],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/1026"
              },
              {
                "id": "DEF-001921",
                "name": "Physical Random Access Channel",
                "abbreviations": [
                  "PRACH"
                ],
                "definitions": [],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/1920"
              },
              {
                "id": "DEF-001922",
                "name": "Packet Random Access Channel",
                "abbreviations": [
                  "PRACH"
                ],
                "definitions": [],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/1921"
              },
              {
                "id": "DEF-002682",
                "name": "Physical Random-Access Channel",
                "abbreviations": [
                  "PRACH"
                ],
                "definitions": [],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/2681"
              },
              {
                "id": "DEF-002743",
                "name": "Physical RACH",
                "abbreviations": [
                  "PRACH"
                ],
                "definitions": [],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/2742"
              }
            ]
          },
          {
            "term": "PUSCH",
            "status": "multiple glossary matches",
            "options": [
              {
                "id": "DEF-001029",
                "name": "PUSCH",
                "abbreviations": [],
                "definitions": [
                  {
                    "definition": "Refers to subframe-PUSCH/slot-PUSCH/subslot-PUSCH or for NB-IoT to NPUSCH.",
                    "source": {
                      "spec": "TS 36.321",
                      "version": "V19.3.0",
                      "clause": "3.1",
                      "source_type": "DEFINITION"
                    }
                  }
                ],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/1028"
              },
              {
                "id": "DEF-001942",
                "name": "Physical Uplink Shared Channel",
                "abbreviations": [
                  "PUSCH"
                ],
                "definitions": [],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/1941"
              }
            ]
          },
          {
            "term": "SBFD",
            "status": "multiple glossary matches",
            "options": [
              {
                "id": "DEF-002372",
                "name": "Sub-Band Full Duplex",
                "abbreviations": [
                  "SBFD"
                ],
                "definitions": [],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/2371"
              },
              {
                "id": "DEF-002669",
                "name": "Sub-Band non-overlapping Full Duplex",
                "abbreviations": [
                  "SBFD"
                ],
                "definitions": [],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/2668"
              },
              {
                "id": "DEF-002767",
                "name": "Subband non-overlapping Full Duplex",
                "abbreviations": [
                  "SBFD"
                ],
                "definitions": [],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/2766"
              }
            ]
          },
          {
            "term": "TS",
            "status": "multiple glossary matches",
            "options": [
              {
                "id": "DEF-000512",
                "name": "Teleservice",
                "abbreviations": [
                  "TS"
                ],
                "definitions": [
                  {
                    "definition": "Is a type of telecommunication service that provides the complete capability, including terminal equipment functions, for communication between users according to standardised protocols and transmission capabilities established by agreement between operators.",
                    "source": {
                      "spec": "TR 21.905",
                      "version": "V19.2.0",
                      "clause": "3",
                      "source_type": "DEFINITION"
                    }
                  }
                ],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/511"
              },
              {
                "id": "DEF-002215",
                "name": "Technical Specification",
                "abbreviations": [
                  "TS"
                ],
                "definitions": [],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/2214"
              },
              {
                "id": "DEF-002216",
                "name": "Time Slot",
                "abbreviations": [
                  "TS"
                ],
                "definitions": [],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/2215"
              }
            ]
          }
        ],
        "glossary_omitted": 0,
        "matching_paths": [
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfigCommon",
            "UplinkConfigCommon",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfigCommon",
            "UplinkConfigCommon-v1700",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-UplinkDedicated",
            "BeamFailureRecoveryConfig",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ReconfigurationWithSync",
            "RACH-ConfigDedicated",
            "CFRA",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-UplinkDedicated",
            "BeamFailureRecoveryConfig",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkDedicated",
            "BeamFailureRecoveryConfig",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ReconfigurationWithSync",
            "ServingCellConfigCommon",
            "UplinkConfigCommon",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ReconfigurationWithSync",
            "ServingCellConfigCommon",
            "UplinkConfigCommon-v1700",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkDedicated",
            "BeamFailureRecoveryConfig",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "BCCH-DL-SCH-Message",
            "BCCH-DL-SCH-MessageType",
            "SIB1",
            "ServingCellConfigCommonSIB",
            "UplinkConfigCommonSIB",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "BCCH-DL-SCH-Message",
            "BCCH-DL-SCH-MessageType",
            "SIB1",
            "ServingCellConfigCommonSIB",
            "UplinkConfigCommonSIB-v1700",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfigCommon",
            "UplinkConfigCommon",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ReconfigurationWithSync",
            "ServingCellConfigCommon",
            "UplinkConfigCommon",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ],
          [
            "BCCH-DL-SCH-Message",
            "BCCH-DL-SCH-MessageType",
            "SIB1",
            "ServingCellConfigCommonSIB",
            "UplinkConfigCommonSIB",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19"
          ]
        ]
      },
      "suggested_groups": [
        {
          "group_id": "GROUP-22e457799bd2",
          "label": "RACH-ConfigGeneric",
          "basis": "same source entry (broad)"
        },
        {
          "group_id": "GROUP-1d01ec2599f7",
          "label": "RACH-ConfigGeneric",
          "basis": "same structure"
        }
      ],
      "markdown_sections": [
        7
      ],
      "section_match_notes": [],
      "evidence": [
        {
          "evidence_id": "E-fa30ccd69e3c3b16",
          "kind": "declaration",
          "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\TS38331_Security_Handover_IE_Inventory.md",
          "line_start": 21334,
          "line_end": 21335,
          "text": "sbfd-RACH-SingleConfig-preambleReceivedTargetPower-r19     INTEGER (-202..-60)                              OPTIONAL                           -- Need R\n    ]]"
        },
        {
          "evidence_id": "E-60e3ebbab277e64c",
          "kind": "description_window",
          "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\TS38331_Security_Handover_IE_Inventory.md",
          "line_start": 32566,
          "line_end": 32572,
          "text": " ResponseWindow-v1610 or ra-ResponseWindow-v1700 is signalled, UE shall ignore the ra-ResponseWindow (without suffix). The field ra-ResponseWindow-v1700 is\n applicable to SCS 480 kHz and SCS 960 kHz. The UE shall ignore this field in case rach-ConfigGeneric is included within an EarlyUL-SyncConfig IE.\n sbfd-RACH-SingleConfig-preambleReceivedTargetPower\n Configures preambleReceivedTargetPower for PRACH transmission in the second PRACH occasions or for Msg3 PUSCH transmission in SBFD symbols if sbfd-RACH-\n SingleConfig is configured, see clause 5 in TS 38.211 [16] and clause 8 in TS 38.213 [13].\n zeroCorrelationZoneConfig\n N-CS configuration, see Table 6.3.3.1-5 in TS 38.211 [16]."
        },
        {
          "evidence_id": "J-7d2d3278fe33aa09",
          "kind": "json_definition",
          "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\ie.json",
          "json_pointer": "/entries/6004/definition",
          "text": "Configures preambleReceivedTargetPower for PRACH transmission in the second PRACH occasions or for Msg3 PUSCH transmission in SBFD symbols if sbfd-RACH-SingleConfig is configured, see clause 5 in TS 38.211 [16] and clause 8 in TS 38.213 [13]."
        }
      ]
    },
    {
      "candidate_id": "W4-1c83809d5877f368",
      "structure": "RACH-ConfigGeneric",
      "field": "zeroCorrelationZoneConfig",
      "field_path": "zeroCorrelationZoneConfig",
      "datatype": "INTEGER",
      "source_entry": "RACH-ConfigGeneric",
      "clause": "6.3.2",
      "printed_parent_start_page": "1136",
      "inventory_group": "Handover execution and target-cell configuration",
      "specification": "TS 38.331 V19.3.0: Security and Handover IE Inventory",
      "scope_origins": [
        "catalog_section_7"
      ],
      "indexed_candidate": false,
      "scope_note": "Review candidate relevance",
      "json_enrichment": {
        "status": "matched",
        "description_status": "source-scoped description",
        "description": "N-CS configuration, see Table 6.3.3.1-5 in TS 38.211 [16].",
        "notes": [
          "Match uses specification, structure/path and datatype, not the name alone.",
          "The JSON reports truncated ancestor paths."
        ],
        "glossary": [
          {
            "term": "TS",
            "status": "multiple glossary matches",
            "options": [
              {
                "id": "DEF-000512",
                "name": "Teleservice",
                "abbreviations": [
                  "TS"
                ],
                "definitions": [
                  {
                    "definition": "Is a type of telecommunication service that provides the complete capability, including terminal equipment functions, for communication between users according to standardised protocols and transmission capabilities established by agreement between operators.",
                    "source": {
                      "spec": "TR 21.905",
                      "version": "V19.2.0",
                      "clause": "3",
                      "source_type": "DEFINITION"
                    }
                  }
                ],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/511"
              },
              {
                "id": "DEF-002215",
                "name": "Technical Specification",
                "abbreviations": [
                  "TS"
                ],
                "definitions": [],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/2214"
              },
              {
                "id": "DEF-002216",
                "name": "Time Slot",
                "abbreviations": [
                  "TS"
                ],
                "definitions": [],
                "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\definition.json",
                "json_pointer": "/entries/2215"
              }
            ]
          }
        ],
        "glossary_omitted": 0,
        "matching_paths": [
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfigCommon",
            "UplinkConfigCommon",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfigCommon",
            "UplinkConfigCommon-v1700",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-UplinkDedicated",
            "BeamFailureRecoveryConfig",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ReconfigurationWithSync",
            "RACH-ConfigDedicated",
            "CFRA",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-UplinkDedicated",
            "BeamFailureRecoveryConfig",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkDedicated",
            "BeamFailureRecoveryConfig",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ReconfigurationWithSync",
            "ServingCellConfigCommon",
            "UplinkConfigCommon",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ReconfigurationWithSync",
            "ServingCellConfigCommon",
            "UplinkConfigCommon-v1700",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkDedicated",
            "BeamFailureRecoveryConfig",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "BCCH-DL-SCH-Message",
            "BCCH-DL-SCH-MessageType",
            "SIB1",
            "ServingCellConfigCommonSIB",
            "UplinkConfigCommonSIB",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "BCCH-DL-SCH-Message",
            "BCCH-DL-SCH-MessageType",
            "SIB1",
            "ServingCellConfigCommonSIB",
            "UplinkConfigCommonSIB-v1700",
            "BWP-UplinkCommon",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfigCommon",
            "UplinkConfigCommon",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "CellGroupConfig",
            "SCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ReconfigurationWithSync",
            "ServingCellConfigCommon",
            "UplinkConfigCommon",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "CellGroupConfig",
            "SpCellConfig",
            "ServingCellConfig",
            "UplinkConfig",
            "BWP-Uplink",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ],
          [
            "BCCH-DL-SCH-Message",
            "BCCH-DL-SCH-MessageType",
            "SIB1",
            "ServingCellConfigCommonSIB",
            "UplinkConfigCommonSIB",
            "BWP-UplinkCommon",
            "AdditionalRACH-ConfigList-r17",
            "AdditionalRACH-Config-r17",
            "RACH-ConfigCommon",
            "RACH-ConfigGeneric",
            "zeroCorrelationZoneConfig"
          ]
        ]
      },
      "suggested_groups": [
        {
          "group_id": "GROUP-22e457799bd2",
          "label": "RACH-ConfigGeneric",
          "basis": "same source entry (broad)"
        },
        {
          "group_id": "GROUP-1d01ec2599f7",
          "label": "RACH-ConfigGeneric",
          "basis": "same structure"
        }
      ],
      "markdown_sections": [
        7
      ],
      "section_match_notes": [],
      "evidence": [
        {
          "evidence_id": "E-dc062e6780793c03",
          "kind": "declaration",
          "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\TS38331_Security_Handover_IE_Inventory.md",
          "line_start": 21317,
          "line_end": 21317,
          "text": "zeroCorrelationZoneConfig           INTEGER(0..15)"
        },
        {
          "evidence_id": "E-7ac92ac36ec3d8b5",
          "kind": "description_window",
          "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\TS38331_Security_Handover_IE_Inventory.md",
          "line_start": 32569,
          "line_end": 32572,
          "text": " Configures preambleReceivedTargetPower for PRACH transmission in the second PRACH occasions or for Msg3 PUSCH transmission in SBFD symbols if sbfd-RACH-\n SingleConfig is configured, see clause 5 in TS 38.211 [16] and clause 8 in TS 38.213 [13].\n zeroCorrelationZoneConfig\n N-CS configuration, see Table 6.3.3.1-5 in TS 38.211 [16]."
        },
        {
          "evidence_id": "J-b80436a5f4b34022",
          "kind": "json_definition",
          "file": "C:\\Users\\atchu\\Downloads\\26Fall-PojectJ-20261022T050145Z-1-001\\26Fall-PojectJ\\ie.json",
          "json_pointer": "/entries/5993/definition",
          "text": "N-CS configuration, see Table 6.3.3.1-5 in TS 38.211 [16]."
        }
      ]
    }
  ]
}
```
