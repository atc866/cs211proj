# TS 38.331 v19.3.0 — 5.7.13 RLM/BFD relaxation

## 5 Procedures



## 5.7 Other



## 5.7.13 RLM/BFD relaxation



## 5.7.13.0 General

In case both low mobility criterion and good serving cell criterion are configured for RLM/BFD relaxation, the UE is allowed to perform RLM and/or BFD relaxation according to requirements specified in TS 38.133 [14] when both relaxed measurement criterion for low mobility and relaxed measurement criterion for good serving cell quality are met.
In case only the good serving cell quality criterion is configured for RLM/BFD relaxation, the UE is allowed to perform RLM and/or BFD relaxation according to requirements specified in TS 38.133 [14] when the relaxed measurement criterion for good serving cell quality is met.
When the short DRX cycle is smaller than or equal to 80 ms and the long DRX cycle is larger than 80 ms then the UE is allowed to perform RLM and/or BFD relaxation while drx-ShortCycleTimer is running and the relaxed measurement criteria are met. In this case the UE does not report change of its relaxation state for RLM and/or BFD relaxation due to start or stop of drx-ShortCycleTimer, if configured.

## 5.7.13.1 Relaxed measurement criterion for low mobility

The relaxed measurement criterion for UE with low mobility in RRC_CONNECTED is fulfilled when:
- (SS-RSRPRef – SS-RSRP) < SSearchDeltaP-Connected,
Where:
- SS-RSRP = current L3 RSRP measurement of the SpCell based on SSB (dB).
- SS-RSRPRef = reference L3 RSRP measurement of the SpCell based on SSB (dB), set as follows:
- After receiving low mobility criterion configuration, or
- After MAC of the CG successfully completes a Random Access procedure after applying a reconfigurationWithSync in spCellConfig of the CG while low mobility criterion is configured, or
- upon an indication from lower layers that a RACH-less handover or an LTM cell switch is successfully completed for the CG while low mobility criterion is configured, or
- If (SS-RSRP - SS-RSRPRef) > 0, or
- If the relaxed measurement criterion has not been met for TSearchDeltaP-Connected:
- The UE shall set the value of SS-RSRPRef to the current SS-RSRP value of the SpCell.

## 5.7.13.2 Relaxed measurement criterion for good serving cell quality

The relaxed measurement criterion of good serving cell quality for RLM is fulfilled when the downlink radio link quality on the configured RLM-RS resource is evaluated to be better than the threshold Qin+XdB, wherein
- Qin is specified in clause 8.1 of TS 38.133 [14].
- X is the parameter offset in goodServingCellEvaluationRLM for the evaluated serving cell.
The relaxed measurement criterion of good serving cell quality for BFD is fulfilled when the downlink radio link quality on the configured BFD-RS resource is evaluated to be better than the threshold Qin+XdB, wherein
- Q in is specified in clause 8.1 of TS 38.133 [14].
- X is the parameter offset in goodServingCellEvaluationBFD for the evaluated serving cell.

