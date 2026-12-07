# TS 38.331 v19.3.0 — 5.4.3 Mobility from NR

## 5 Procedures



## 5.4 Inter-RAT mobility



## 5.4.3 Mobility from NR



## 5.4.3.1 General

Figure 5.4.3.1-1: Mobility from NR, successful
Figure 5.4.3.1-2: Mobility from NR, failure
The purpose of this procedure is to move a UE in RRC_CONNECTED to a cell using other RAT, e.g. E-UTRA, UTRA-FDD. The mobility from NR procedure covers the following type of mobility:
- handover, i.e. the MobilityFromNRCommand message includes radio resources that have been allocated for the UE in the target cell;

## 5.4.3.2 Initiation

The network initiates the mobility from NR procedure to a UE in RRC_CONNECTED, possibly in response to a MeasurementReport or an MCGFailureInformation message, by sending a MobilityFromNRCommand message. The network applies the procedure as follows:
- the procedure is initiated only when AS security has been activated, and SRB2 with at least one DRB or multicast MRB have been setup and not suspended;
- the procedure is not initiated if any DAPS bearer is configured;

## 5.4.3.3 Reception of the MobilityFromNRCommand by the UE

The UE shall:
1> stop timer T310, if running;
1> stop timer T312, if running;
1> if T316 is running:
2> stop timer T316;
2> if the UE supports RLF-Report for fast MCG recovery procedure as specified in 38.306 [26]:
3> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
3> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
2> else:
3> clear the information included in VarRLF-Report, if any;
1> if T390 is running:
2> stop timer T390 for all access categories;
2> perform the actions as specified in 5.3.14.4;
1> if the targetRAT-Type is set to eutra:
2> consider inter-RAT mobility as initiated towards E-UTRA;
2> forward the nas-SecurityParamFromNR to the upper layers, if included;
1> else if the targetRAT-Type is set to utra-fdd:
2> consider inter-RAT mobility as initiated towards UTRA-FDD;
2> forward the nas-SecurityParamFromNR to the upper layers, if included;
1> access the target cell indicated in the inter-RAT message in accordance with the specifications of the target RAT.

## 5.4.3.4 Successful completion of the mobility from NR

Upon successfully completing the handover, at the source side the UE shall:
1> if T316 was not running at the time of receiving MobilityFromNRCommand and if the UE was configured with successHO-Config when connected to the source PCell and the targetRAT-Type is set to eutra:
2> perform the actions for the successful handover report determination for inter-RAT handover as specified in clause 5.7.10.6.
1> reset MAC;
1> stop all timers that are running except T325, T330 and T400;
1> release ran-NotificationAreaInfo, if stored;
1> release the AS security context including the KRRCenc key, the KRRCint key, the KUPint key and the KUPenc key, if stored;
1> release all radio resources, including release of the RLC entity and the MAC configuration;
1> release the associated PDCP entity and SDAP entity for all established RBs;
NOTE : PDCP and SDAP configured by the source RAT prior to the handover that are reconfigured and re-used by target RAT when delta signalling (i.e., during inter-RAT intra-system handover when fullConfig is not present) is used, are not released as part of this procedure.
1> if the UE is configured with any application layer measurement configuration:
2> inform upper layers about the release of all application layer measurement configurations;
2> release all application layer measurement configurations including their fields in UE variables VarAppLayerIdleConfig and VarAppLayerPLMN-ListConfig;
2> discard any application layer measurement reports which were not yet fully submitted to lower layers for transmission;
2> consider itself not to be configured to send application layer measurement reports;
1> discard the logged measurement entries and entries associated with configuration and cell information included in VarCSI-LogMeasReport, if any;
1> if the targetRAT-Type is set to eutra and the nas-SecurityParamFromNR is included: or
1> if the targetRAT-Type is set to utra-fdd:
2> indicate the release of the RRC connection to upper layers together with the release cause 'other'.

## 5.4.3.5 Mobility from NR failure

The UE shall:
1> if the UE does not succeed in establishing the connection to the target radio access technology:
2> if the targetRAT-Type in the received MobilityFromNRCommand is set to eutra and the UE supports Radio Link Failure Report for Inter-RAT MRO EUTRA:
3> store handover failure information in VarRLF-Report according to 5.3.10.5;
2> if voiceFallbackIndication is included in the MobilityFromNRCommand message; or
2> if the mobility from NR procedure is for emergency services fallback as specified in TS 23.502 [43]:
3> attempt to select an E-UTRA cell:
4> if a suitable E-UTRA cell is selected; or
4> if no suitable E-UTRA cell is available and an acceptable E-UTRA cell supporting emergency call is selected when the UE has an ongoing emergency call:
5> perform the actions upon going to RRC_IDLE as specified in 5.3.11, with release cause 'RRC connection failure';
4> else:
5> revert back to the configuration used in the source PCell;
5> initiate the connection re-establishment procedure as specified in clause 5.3.7;
NOTE: It is left to UE implementation to determine whether the mobility from NR procedure is for emergency services fallback as specified in TS 23.502 [43].
2> else:
3> revert back to the configuration used in the source PCell;
3> initiate the connection re-establishment procedure as specified in clause 5.3.7;
1> else if the UE is unable to comply with any part of the configuration included in the MobilityFromNRCommand message; or
1> if there is a protocol error in the inter RAT information included in the MobilityFromNRCommand message, causing the UE to fail the procedure according to the specifications applicable for the target RAT:
2> if the targetRAT-Type in the received MobilityFromNRCommand is set to eutra and the UE supports Radio Link Failure Report for Inter-RAT MRO EUTRA:
3> store handover failure information in VarRLF-Report according to 5.3.10.5;
2> revert back to the configuration used in the source PCell;
2> initiate the connection re-establishment procedure as specified in clause 5.3.7.

