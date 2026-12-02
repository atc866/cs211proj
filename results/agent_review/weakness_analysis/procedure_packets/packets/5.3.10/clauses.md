# TS 38.331 v19.3.0 — 5.3.10 Radio link failure related actions

## 5 Procedures



## 5.3 Connection control



## 5.3.10 Radio link failure related actions



## 5.3.10.1 Detection of physical layer problems in RRC_CONNECTED

The UE shall:
1> if any DAPS bearer is configured, upon receiving N310 consecutive "out-of-sync" indications for the source SpCell from lower layers and T304 is running:
2> start timer T310 for the source SpCell.
1> upon receiving N310 consecutive "out-of-sync" indications for the SpCell from lower layers while neither T300, T301, T304, T311, T316 nor T319 are running:
2> start timer T310 for the corresponding SpCell.

## 5.3.10.2 Recovery of physical layer problems

Upon receiving N311 consecutive "in-sync" indications for the SpCell from lower layers while T310 is running, the UE shall:
1> stop timer T310 for the corresponding SpCell.
1> stop timer T312 for the corresponding SpCell, if running.
NOTE 1: In this case, the UE maintains the RRC connection without explicit signalling, i.e. the UE maintains the entire radio resource configuration.
NOTE 2: Periods in time where neither "in-sync" nor "out-of-sync" is reported by L1 do not affect the evaluation of the number of consecutive "in-sync" or "out-of-sync" indications.

## 5.3.10.3 Detection of radio link failure

The UE shall:
1> if any DAPS bearer is configured and T304 is running:
2> upon T310 expiry in source SpCell; or
2> upon random access problem indication from source MCG MAC; or
2> upon indication from source MCG RLC that the maximum number of retransmissions has been reached; or
2> upon consistent uplink LBT failure indication from source MCG MAC:
3> consider radio link failure to be detected for the source MCG i.e. source RLF;
3> suspend the transmission and reception of all DRBs and multicast MRBs in the source MCG;
3> reset MAC for the source MCG;
3> release the source connection.
1> else:
2> during a DAPS handover: the following only applies for the target PCell;
2> upon T310 expiry in PCell; or
2> upon T312 expiry in PCell; or
2> upon random access problem indication from MCG MAC while neither T300, T301, T304, T311 nor T319 are running and SDT procedure is not ongoing; or
2> upon indication from MCG RLC that the maximum number of retransmissions has been reached while SDT procedure is not ongoing; or
2> if connected as an IAB-node, upon BH RLF indication received on BAP entity from the MCG; or
2> upon consistent uplink LBT failure indication from MCG MAC while T304 is not running:
3> if the indication is from MCG RLC and CA duplication is configured and activated for MCG, and for the corresponding logical channel allowedServingCells only includes SCell(s):
4> initiate the failure information procedure as specified in 5.7.5 to report RLC failure.
3> else:
4> consider radio link failure to be detected for the MCG, i.e. MCG RLF;
4> discard any segments of segmented RRC messages stored according to 5.7.6.3;
NOTE 1: Void.
4> if AS security has not been activated:
5> perform the actions upon going to RRC_IDLE as specified in 5.3.11, with release cause 'other';-
4> else if AS security has been activated but SRB2 and at least one DRB or multicast MRB or, for IAB and NCR, SRB2, have not been setup:
5> store the radio link failure information in the VarRLF-Report as described in clause 5.3.10.5;
5> perform the actions upon going to RRC_IDLE as specified in 5.3.11, with release cause 'RRC connection failure';
4> else:
5> store the radio link failure information in the VarRLF-Report as described in clause 5.3.10.5;
5> if MP is configured:
6> if T316 is configured, and MP indirect path transmission is not suspended; and
6> if neither MP indirect path change nor MP indirect path addition is ongoing:
7> initiate the MCG failure information procedure as specified in 5.7.3b to report MCG radio link failure.
6> else:
7> initiate the connection re-establishment procedure as specified in 5.3.7.
5> else:
6> if the UE supports RLF-Report for fast MCG recovery procedure and if T316 is configured:
7> if the SCG is deactivated at the moment of detecting RLF in the MCG:
8> set the mcg-RecoveryFailureCause in the VarRLF-Report to scg-Deactivated;
8> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
7> else if SCG transmission is suspended at the moment of detecting RLF in the MCG:
8> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
8> set the scg-FailureCause value in the VarRLF-Report according to 5.7.3.5;
8> set the elapsedTimeSCG-Failure in the VarRLF-Report to the time elapsed between SCG failure and the MCG failure;
6> if T316 is configured; and
6> if SCG transmission is not suspended; and
6> if the SCG is not deactivated; and
6> if neither PSCell change nor PSCell addition is ongoing (i.e. timer T304 for the NR PSCell is not running in case of NR-DC or timer T307 of the E-UTRA PSCell is not running as specified in TS 36.331 [10], clause 5.3.10.10, in NE-DC):
7> initiate the MCG failure information procedure as specified in 5.7.3b to report MCG radio link failure.
6> else:
7> initiate the connection re-establishment procedure as specified in 5.3.7.
A L3 U2N Relay UE, L2 U2N Relay UE in case of single hop or the L2 Last U2N Relay UE shall:
1> upon detecting radio link failure:
2> either indicate to upper layers (to trigger PC5 unicast link release with the connected L2 U2N Remote UE(s) or with its child UE(s)) or send NotificationMessageSidelink to the connected L2/L3 U2N Remote UE(s) or to the child UE(s)) in accordance with 5.8.9.10.
A N3C Relay UE shall:
1> upon detecting radio link failure:
2> indicates to the associated N3C remote UE via the Non-3GPP Connection.
NOTE 2: How the N3C Relay UE indicates Uu RLF on the Non-3GPP Connection is left to implementation.
The UE shall:
1> upon T310 expiry in PSCell; or
1> upon T312 expiry in PSCell; or
1> upon random access problem indication from SCG MAC; or
1> upon indication from SCG RLC that the maximum number of retransmissions has been reached; or
1> if connected as an IAB-node, upon BH RLF indication received on BAP entity from the SCG; or
1> upon consistent uplink LBT failure indication from SCG MAC:
2> if the indication is from SCG RLC and CA duplication is configured and activated for SCG, and for the corresponding logical channel allowedServingCells only includes SCell(s):
3> initiate the failure information procedure as specified in 5.7.5 to report RLC failure.
2> else:
3> consider radio link failure to be detected for the SCG, i.e. SCG RLF;
3> if the SCG is deactivated:
4> stop radio link monitoring on the SCG;
4> indicate to lower layers to stop beam failure detection on the PSCell;
3> if MCG transmission is not suspended:
4> initiate the SCG failure information procedure as specified in 5.7.3 to report SCG radio link failure.
3> else:
4> if the UE is in NR-DC:
5> if the UE supports RLF-Report for fast MCG recovery procedure and if the UE detected SCG failure while the timer T316 was running:
6> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
6> set the scg-FailureCause in the VarRLF-Report value according to 5.7.3.5;
6> set the elapsedTimeSCG-Failure in the VarRLF-Report to the time elapsed between MCG failure and the SCG failure;
6> include scg-FailedAfterMCG;
5> initiate the connection re-establishment procedure as specified in 5.3.7;
4> else (the UE is in (NG)EN-DC):
5> initiate the connection re-establishment procedure as specified in TS 36.331 [10], clause 5.3.7;

## 5.3.10.4 RLF cause determination

The UE shall set the rlf-Cause in the VarRLF-Report as follows:
1> if the UE declares radio link failure due to T310 expiry:
2> set the rlf-Cause as t310-Expiry;
1> else if the UE declares radio link failure due to the random access problem indication from MCG MAC:
2> if the random access procedure was initiated for beam failure recovery:
3> set the rlf-Cause as beamFailureRecoveryFailure;
2> else:
3> set the rlf-Cause as randomAccessProblem;
1> else if the UE declares radio link failure due to the reaching of maximum number of retransmissions from the MCG RLC:
2> set the rlf-Cause as rlc-MaxNumRetx;
1> else if the UE declares radio link failure due to consistent uplink LBT failures:
2> set the rlf-Cause as lbtFailure;
1> else if the IAB-MT declares radio link failure due to the reception of a BH RLF indication on BAP entity:
2> set the rlf-Cause as bh-rlfRecoveryFailure.
1> else if the UE declares radio link failure due to T312 expiry:
2> set the rlf-Cause as t312-Expiry;

## 5.3.10.5 RLF report content determination

The UE shall determine the content in the VarRLF-Report as follows:
1> clear the information included in VarRLF-Report, if any;
1> if the UE is not in SNPN access mode, set the plmn-IdentityList to include the list of EPLMNs stored by the UE (i.e. including the RPLMN);
1> else if the UE is in SNPN access mode, set the snpn-IdentityList to include the list of equivalent SNPNs stored by the UE (i.e., including the registered SNPN identity);
1> set the measResultLastServCell to include the cell level RSRP, RSRQ and the available SINR, of the source PCell (in case HO failure) or PCell (in case RLF) based on the available SSB and CSI-RS measurements collected up to the moment the UE detected failure;
1> if the UE supports RLF-Report for CHO with candidate SCG(s) and if the UE was configured with condExecutionCond and condExecutionCondPSCell:
2> set the measResultLastServPSCell to include the cell level RSRP, RSRQ and the available SINR, of the source PSCell (in case of PSCell change) or PSCell (if available, in case of no PSCell change) based on the available SSB and CSI-RS measurements collected up to the moment the UE detected the failure;
2> if the UE does not support RLF-Report for fast MCG recovery procedure or if T316 is not configured:
3> set pSCellId to the global cell identity and tracking area code, if available, and otherwise the physical cell identity and carrier frequency of the source PSCell (in case of PSCell change) or PSCell (in case of no PSCell change);
1> if measRSSI-ReportConfig is configured for the measObject indicated as the servingCellMO of the source PCell (in case HO failure) or PCell (in case of RLF), set the measResultLastServCellRSSI to the linear average of the available RSSI sample value(s) provided by lower layers for the frequency of the source PCell (in case HO failure) or PCell (in case of RLF) up to the moment the UE detected the failure;
1> if the SS/PBCH block-based measurement quantities are available:
2> set the rsIndexResults in measResultLastServCell to include all the available measurement quantities of the source PCell (in case HO failure) or PCell (in case RLF), ordered such that the highest SS/PBCH block RSRP is listed first if SS/PBCH block RSRP measurement results are available, otherwise the highest SS/PBCH block RSRQ is listed first if SS/PBCH block RSRQ measurement results are available, otherwise the highest SS/PBCH block SINR is listed first, based on the available SS/PBCH block based measurements collected up to the moment the UE detected failure;
2> if the UE supports RLF-Report for CHO with candidate SCG(s) and if the UE was configured with condExecutionCond and condExecutionCondPSCell:
3> set the rsIndexResults in measResultLastServPSCell to include all the available measurement quantities of the source PSCell (in case of PSCell change) or PSCell (in case of no PSCell change), ordered such that the highest SS/PBCH block RSRP is listed first if SS/PBCH block RSRP measurement results are available, otherwise the highest SS/PBCH block RSRQ is listed first if SS/PBCH block RSRQ measurement results are available, otherwise the highest SS/PBCH block SINR is listed first, based on the available SS/PBCH block based measurements collected up to the moment the UE detected failure;
1> if the CSI-RS based measurement quantities are available:
2> set the rsIndexResults in measResultLastServCell to include all the available measurement quantities of the source PCell (in case HO failure) or PCell (in case RLF), ordered such that the highest CSI-RS RSRP is listed first if CSI-RS RSRP measurement results are available, otherwise the highest CSI-RS RSRQ is listed first if CSI-RS RSRQ measurement results are available, otherwise the highest CSI-RS SINR is listed first, based on the available CSI-RS based measurements collected up to the moment the UE detected failure;
2> if the UE supports RLF-Report for CHO with candidate SCG(s) and if the UE was configured with condExecutionCond and condExecutionCondPSCell:
3> set the rsIndexResults in measResultLastServPSCell to include all the available measurement quantities of the source PSCell (in case of PSCell change) or PSCell (in case of no PSCell change), ordered such that the highest CSI-RS RSRP is listed first if CSI-RS RSRP measurement results are available, otherwise the highest CSI-RS RSRQ is listed first if CSI-RS RSRQ measurement results are available, otherwise the highest CSI-RS SINR is listed first, based on the available CSI-RS based measurements collected up to the moment the UE detected failure;
1> if the UE supports RLF-Report for MCG LTM cell switch and if the UE was configured with ltm-Config associated with the MCG when connected to the source PCell (in case of HO failure) or PCell (in case of RLF) and if the SS/PBCH block-based L1-RSRP measurements performed based on LTM-CSI-ReportConfig are available:
2> set the resultsSSB-Indexes in measResultL1-LastServCell to include all the available SS/PBCH block-based L1-RSRP values of the source PCell (in case HO failure) or PCell (in case RLF), ordered such that the highest SS/PBCH block L1-RSRP measurement is listed first, based on the available SS/PBCH block-based L1-RSRP collected up to the moment the UE detected failure;
1> for each of the configured measObjectNR in which measurements are available or in which the associated reportConfigNR is configured as conditional handover with time-based or location-based trigger condition:
2> if the SS/PBCH block-based measurement quantities are available:
3> set the measResultListNR in measResultNeighCells to include all the available measurement quantities of the best measured cells, other than the source PCell (in case HO failure) or PCell (in case RLF) and other than the source PSCell (in case of PSCell change) or PSCell (in case of no PSCell change) if the UE was configured with condExecutionCond and condExecutionCondPSCell and if the UE supports RLF-Report for CHO with candidate SCG(s), ordered such that the cell with highest SS/PBCH block RSRP is listed first if SS/PBCH block RSRP measurement results are available, otherwise the cell with highest SS/PBCH block RSRQ is listed first if SS/PBCH block RSRQ measurement results are available, otherwise the cell with highest SS/PBCH block SINR is listed first, based on the available SS/PBCH block based measurements collected up to the moment the UE detected failure;
3> for each neighbour cell included, include the optional fields that are available;
NOTE 0a: For the neighboring cells included in measResultListNR in measResultNeighCells ordered based on the SS/PBCH block measurement quantities, UE also includes the CSI-RS based measurement quantities, if available.
2> if the CSI-RS based measurement quantities are available:
3> set the measResultListNR in measResultNeighCells to include all the available measurement quantities of the best measured cells, other than the source PCell (in case HO failure) or PCell (in case RLF), and other than the source PSCell (in case of PSCell change) or PSCell (in case of no PSCell change) if the UE was configured with condExecutionCond and condExecutionCondPSCell and if the UE supports RLF-Report for CHO with candidate SCG(s), ordered such that the cell with highest CSI-RS RSRP is listed first if CSI-RS RSRP measurement results are available, otherwise the cell with highest CSI-RS RSRQ is listed first if CSI-RS RSRQ measurement results are available, otherwise the cell with highest CSI-RS SINR is listed first, based on the available CSI-RS based measurements collected up to the moment the UE detected radio link failure;
3> for each neighbour cell included, include the optional fields that are available;
NOTE 0b: For ordering the neighboring cells based on the CSI-RS measurement quantities, UE includes measurements only for the cells not yet included in measResultListNR in measResultNeighCells to avoid overriding SS/PBCH block-based ordered measurements.
2> if measurement quantities are not available and if the UE supports RLF-Report for conditional handover with time-based or location-based trigger condition in NTN:
3> set physCellId in measResultListNR in measResultNeighCells to include the physical cell identity of the neighbour cells that are candidate cells for which the reconfigurationWithSync is included in the masterCellGroup in the MCG VarConditionalReconfig at the moment of the detected failure;
3> for each neighbour cell included, include the optional fields that are available;
2> for each neighbour cell, if any, included in measResultListNR in measResultNeighCells:
3> if the UE supports RLF-Report for conditional handover and if the neighbour cell is one of the candidate cells for which the reconfigurationWithSync is included in the masterCellGroup in the MCG VarConditionalReconfig at the moment of the detected failure and if the related MCG VarConditionalReconfig only concerns measurement-based trigger condition; or
3> if the UE supports RLF-Report for conditional handover with time-based or location-based trigger condition in NTN and if the neighbour cell is one of the candidate cells for which the reconfigurationWithSync is included in the masterCellGroup in the MCG VarConditionalReconfig at the moment of the detected failure; or
3> if the UE supports RLF-Report for CHO with candidate SCG(s) and if the neighbour cell is one of the candidate cells for which the reconfigurationWithSync is included in the masterCellGroup in the MCG VarConditionalReconfig at the moment of the detected failure:
4> set choConfig in MeasResult2NR to the execution condition for each measId within condTriggerConfig associated to the neighbour cell within the MCG VarConditionalReconfig;
4> if the first entry of choConfig corresponds to a fulfilled execution condition at the moment of handover failure, or radio link failure; or
4> if the second entry of choConfig, if available, corresponds to a fulfilled execution condition at the moment of handover failure, or radio link failure:
5> set firstTriggeredEvent to the execution condition condFirstEvent corresponding to the first entry of choConfig or to the execution condition condSecondEvent corresponding to the second entry of choConfig, whichever execution condition was fulfilled first in time;
5> set timeBetweenEvents to the elapsed time between the point in time of fulfilling the condition in choConfig that was fulfilled first in time, and the point in time of fulfilling the condition in choConfig that was fulfilled second in time, if both the first execution condition corresponding to the first entry and the second execution condition corresponding to the second entry in the choConfig were fulfilled;
4> if the UE supports RLF-Report for conditional handover with time-based or location-based trigger condition and if one entry of choConfig concerns condEventD2;
5> set distanceFromReference2 to the measured distance between the UE and the moving reference location of the neighbour cell, at the moment of handover failure, or radio link failure;
1> if the UE supports RLF-Report for conditional handover with time-based or location-based trigger condition and if one entry of choConfig concerns condEventD2:
2> set distanceFromReference1 to the measured distance between the UE and the serving cell moving reference location, at the moment of handover failure or radio link failure;
1> if the UE supports RLF-Report for CHO with candidate SCG(s), for each entry of condReconfigList in the MCG VarConditionalReconfig including both condExecutionCond and condExecutionCondPSCell at the moment of handover failure, or radio link failure, include an entry in cho-WithCandidateSCGInfoList and set the values as follows:
2> if all triggering events of both condExecutionCond and condExecutionCondPSCell of the concerned entry of condReconfigList are fulfilled at the moment of handover failure, or radio link failure:
3> set firstFulfilledConfig to cho if condExecutionCond was fulfilled first or cpac if condExecutionCondPSCell was fulfilled first;
3> set timeBetweenFulfillment to the elapsed time between the fulfillments of the last triggering events of the two execution conditions;
2> else if all triggering events of only one of the condExecutionCond or condExecutionCondPSCell of the concerned entry of condReconfigList is fulfilled at the moment of handover failure, or radio link failure:
3> set firstFulfilledConfig to cho or cpac, whichever was fulfilled;
3> set timeBetweenLastFulfillmentAndFailureEvent to the elapsed time between the point in time of fulfilling the last triggering event of the fulfilled execution condition and the RLF;
2> set the pCellId to the global cell identity and tracking area code, if available, and otherwise the physical cell identity and carrier frequency, of the target candidate PCell stored in the condRRCReconfig of the concerned entry of condReconfigList;
2> set the psCellId to the global cell identity and tracking area code, if available, and otherwise the physical cell identity and carrier frequency, of the target candidate PSCell stored in the condRRCReconfig of the concerned entry of condReconfigList;
2> if after receiving this CHO with candidate SCG(s) configuration, the UE received a conditional handover configuration including condRRCReconfig not associated with condExecutionCondPSCell for the same target candidate PCell as set in pCellId:
3> set fulfilledConfigWhenChoOnly to cho if condExecutionCond was fulfilled at the time of receiving the last conditional handover configuration or cpac if condExecutionCondPSCell was fulfilled at the time of receiving the last conditional handover configuration, otherwise set fulfilledConfigWhenChoOnly to neither;
1> if the UE supports RLF-Report for MCG LTM cell switch, and if the UE was configured with ltm-Config associated with the MCG when connected to the source PCell (in case of HO failure) or PCell (in case of RLF), for each neighbour MCG LTM candidate cell:
2> if SS/PBCH block-based L1-RSRP measurement quantities performed based on LTM-CSI-ReportConfig are available:
3> set the measResultL1-NeighCells to include all the available SS/PBCH block-based L1-RSRP measurement results, ordered such that the cell with highest SS/PBCH block-based L1-RSRP (of all SS/PBCH block-based L1-RSRP measurement results for the cell) is listed first;
3> for each neighbour frequency included, include the optional fields that are available;
1> for each of the configured measObjectNR associated with neighboring cells if the associated reportConfigNR includes measRSSI-ReportConfig:
2> set the measResultNeighFreqRSSI in the measResultNeighFreqListRSSI to the linear average of the available RSSI sample value(s) provided by lower layers for the frequencies other than the frequency of the source PCell (in case HO failure) or of the PCell (in case RLF), up to the moment the UE detected failure:
3> for each neighbour frequency included, include the optional fields that are available;
1> for each of the configured EUTRA frequencies in which measurements are available;
2> set the measResultListEUTRA in measResultNeighCells to include the best measured cells, ordered such that the cell with highest RSRP is listed first if RSRP measurement results are available, otherwise the cell with highest RSRQ is listed first, and based on measurements collected up to the moment the UE detected failure;
3> for each neighbour cell included, include the optional fields that are available;
NOTE 1: The measured quantities are filtered by the L3 filter as configured in the mobility measurement configuration. The measurements are based on the time domain measurement resource restriction, if configured. Exclude-listed cells are not required to be reported.
1> set the c-RNTI to the C-RNTI used in the source PCell (in case HO failure) or PCell (in case RLF);
1> if the failure is detected due to reconfiguration with sync failure as described in 5.3.5.8.3, set the fields in VarRLF-report as follows:
2> set the connectionFailureType to hof;
2> if the UE supports RLF-Report for DAPS handover and if any DAPS bearer was configured while T304 was running:
3> set lastHO-Type to daps;
3> if radio link failure was detected in the source PCell, according to clause 5.3.10.3:
4> set timeConnSourceDAPS-Failure to the time between the initiation of the DAPS handover execution and the radio link failure detected in the source PCell while T304 was running;
4> set the rlf-Cause to the trigger for detecting the source radio link failure in accordance with clause 5.3.10.4;
2> if the UE supports RLF-Report for conditional handover or if the UE supports RLF-Report for CHO with candidate SCG(s), and if configuration of the conditional handover is available in the MCG VarConditionalReconfig at the moment of the handover failure:
3> if the UE executed a conditional handover toward target PCell according to the condRRCReconfig of the target PCell:
4> set timeSinceCHO-Reconfig to the time elapsed between the execution of the last RRCReconfiguration message including reconfigurationWithSync for the target PCell of the failed conditional handover, and the reception in the source PCell of the last applied conditionalReconfiguration including the condRRCReconfig of the target PCell of the failed conditional handover;
3> else:
4> set timeSinceCHO-Reconfig to the time elapsed between the execution of the last RRCReconfiguration message including reconfigurationWithSync for the target PCell of the failed handover, and the reception in the source PCell of the last conditionalReconfiguration including the condRRCReconfig;
3> set choCandidateCellList to include the global cell identity, if available, and otherwise to the physical cell identity and carrier frequency of each of the candidate target cells for conditional handover included in condRRCReconfig within the MCG VarConditionalReconfig at the time of the failed handover, excluding the candidate target cells included in measResultNeighCells;
2> if the UE supports RLF-Report for conditional handover and if the last executed RRCReconfiguration message including reconfigurationWithSync was concerning a conditional handover:
3> set lastHO-Type to cho;
2> else if the UE supports RLF-Report for MCG LTM cell switch and if the last executed RRCReconfiguration message including reconfigurationWithSync was concerning an MCG LTM cell switch:
3> set lastHO-Type to ltm;
2> else if the UE supports RLF-Report for CHO with candidate SCG(s) and if the last executed RRCReconfiguration message including reconfigurationWithSync was concerning CHO with candidate SCG(s):
3> set lastHO-Type to choWithCandidateSCG;
2> set the nrFailedPCellId in failedPCellId to the global cell identity and tracking area code, if available, and otherwise to the physical cell identity and carrier frequency of the target PCell of the failed handover or a failed MCG LTM cell switch;
2> include nrPreviousCell in previousPCellId and set it to the global cell identity and tracking area code of the PCell where the last RRCReconfiguration message including reconfigurationWithSync was applied;
2> set the timeConnFailure to the elapsed time since the execution of the last RRCReconfiguration message including the reconfigurationWithSync;
1> else if the failure is detected due to Mobility from NR failure as described in 5.4.3.5, set the fields in VarRLF-report as follows:
2> set the connectionFailureType to hof;
2> if last MobilityFromNRCommand concerned a failed inter-RAT handover from NR to E-UTRA and if the UE supports Radio Link Failure Report for Inter-RAT MRO EUTRA (NR to EUTRA):
3> set the eutraFailedPCellId in failedPCellId to the global cell identity and tracking area code, if available, and otherwise to the physical cell identity and carrier frequency of the target PCell of the failed handover;
2> include nrPreviousCell in previousPCellId and set it to the global cell identity and tracking area code of the PCell where the last MobilityFromNRCommand message was received;
2> set the timeConnFailure to the elapsed time since the initialization of the handover associated to the last MobilityFromNRCommand message;
2> if the UE supports RLF report for inter-system handover for voice fallback and if voiceFallbackIndication is included in the last MobilityFromNRCommand:
3> include the voiceFallbackHO;
1> else if the failure is detected due to radio link failure as described in 5.3.10.3, set the fields in VarRLF-report as follows:
2> set the connectionFailureType to rlf;
2> set the rlf-Cause to the trigger for detecting radio link failure in accordance with clause 5.3.10.4;
2> set the nrFailedPCellId in failedPCellId to the global cell identity and the tracking area code, if available, and otherwise to the physical cell identity and carrier frequency of the PCell where radio link failure is detected;
2> if an RRCReconfiguration message including the reconfigurationWithSync was applied before the connection failure:
3> if the last successfully executed RRCReconfiguration message including the reconfigurationWithSync concerned an intra NR handover or an MCG LTM cell switch and the target cell of the intra NR handover or MCG LTM cell switch was the PCell where radio link failure is detected; and
3> if T316 was not running before entering the PCell in which the radio link failure was detected; and
3> if T311 was not running before entering the PCell in which the radio link failure was detected:
4> include the nrPreviousCell in previousPCellId and set it to the global cell identity and the tracking area code of the source PCell of the intra NR handover or MCG LTM cell switch concerning the last successfully executed RRCReconfiguration message including reconfigurationWithSync;
4> if the UE supports RLF-Report for DAPS handover and if the last executed RRCReconfiguration message including reconfigurationWithSync was concerning a DAPS handover:
5> set lastHO-Type to daps;
4> else if the UE supports RLF-Report for conditional handover and if the last executed RRCReconfiguration message including reconfigurationWithSync was concerning a conditional handover:
5> set lastHO-Type to cho;
4> else if the UE supports RLF-Report for MCG LTM cell switch and if the last executed RRCReconfiguration message including reconfigurationWithSync was concerning an MCG LTM cell switch:
5> set lastHO-Type to ltm;
4> else if the UE supports RLF-Report for CHO with candidate SCG(s) and if the last executed RRCReconfiguration message including reconfigurationWithSync was concerning CHO with candidate SCG(s):
5> set lastHO-Type to choWithCandidateSCG;
4> set the timeConnFailure to the elapsed time since the execution of the last RRCReconfiguration message including the reconfigurationWithSync;
3> else if the last RRCReconfiguration message including the reconfigurationWithSync concerned a handover to NR from E-UTRA and if the UE supports Radio Link Failure Report for Inter-RAT MRO EUTRA:
4> include the eutraPreviousCell in previousPCellId and set it to the global cell identity and the tracking area code of the E-UTRA PCell where the last RRCReconfiguration message including reconfigurationWithSync was received embedded in E-UTRA RRC message MobilityFromEUTRACommand message as specified in TS 36.331 [10] clause 5.4.3.3;
4> set the timeConnFailure to the elapsed time since reception of the last RRCReconfiguration message including the reconfigurationWithSync embedded in E-UTRA RRC message MobilityFromEUTRACommand message as specified in TS 36.331 [10] clause 5.4.3.3;
2> if configuration of the conditional handover is available in the MCG VarConditionalReconfig at the moment of declaring the radio link failure:
3> set timeSinceCHO-Reconfig to the time elapsed between the detection of the radio link failure, and the reception, in the PCell, of the last conditionalReconfiguration including the condRRCReconfig message;
3> set choCandidateCellList to include the global cell identity if available, and otherwise to the physical cell identity and carrier frequency of each of all the candidate target cells for conditional handover included in condRRCReconfig within the MCG VarConditionalReconfig at the time of radio link failure, excluding the candidate target cells included in measResultNeighCells;
1> if connectionFailureType is rlf and the rlf-Cause is set to randomAccessProblem or beamFailureRecoveryFailure; or
1> if connectionFailureType is rlf and the rlf-Cause is set to lbtFailure and the radio link failure is detected during the random access procedure; or
1> if connectionFailureType is hof and if the failed handover is an intra-RAT reconfiguration with sync and if a random-access procedure was triggered for the failed reconfiguration with sync:
2> set the ra-InformationCommon to include the random-access related information as described in clause 5.7.10.5;
1> if connectionFailureType is rlf and the rlf-Cause is set to lbtFailure, and the radio link failure is not detected during the random access procedure:
2> set the locationAndBandwidth and subcarrierSpacing in bwp-Info associated to the UL BWP in which the consistent uplink LBT failure was detected;
1> if the rlf-Cause is set to t310-Expiry or t312-Expiry:
2> set the ssbRLMConfigBitmap and/or csi-rsRLMConfigBitmap in measResultLastServCell to include the radio link monitoring configuration of the last serving cell, if available;
1> if available, set the locationInfo as in 5.3.3.7.
The UE may discard the radio link failure information or handover failure information, i.e. release the UE variable VarRLF-Report, 48 hours after the radio link failure/handover failure is detected.
NOTE 2: In this clause, the term 'handover failure' has been used to refer to 'reconfiguration with sync failure'.
NOTE 3: When both CHO with candidate SCG(s) configuration and complementary CHO only configuration (for the same target candidate cell) are configured to the UE, the UE reports the CHO with candidate SCG(s) related information in the RLF-Report.

