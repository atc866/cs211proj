# TS 38.331 v19.3.0 — 5.7.3 SCG failure information

## 5 Procedures



## 5.7 Other



## 5.7.3 SCG failure information



## 5.7.3.1 General

Figure 5.7.3.1-1: SCG failure information
The purpose of this procedure is to inform E-UTRAN or NR MN about an SCG failure the UE has experienced i.e. SCG radio link failure, beam failure of the PSCell while the SCG is deactivated, failure of SCG reconfiguration with sync, SCG configuration failure for RRC message on SRB3, SCG integrity check failure, and consistent uplink LBT failures on PSCell for operation with shared spectrum channel access.

## 5.7.3.2 Initiation

A UE initiates the procedure to report SCG failures when neither MCG nor SCG transmission is suspended and when one of the following conditions is met:
1> upon detecting radio link failure for the SCG, in accordance with clause 5.3.10.3;
1> upon detecting beam failure of the PSCell while the SCG is deactivated, in accordance with TS 38.321[3];
1> upon reconfiguration with sync failure of the SCG, in accordance with clause 5.3.5.8.3;
1> upon SCG configuration failure, in accordance with clause 5.3.5.8.2;
1> upon integrity check failure indication from SCG lower layers concerning SRB3.
Upon initiating the procedure, the UE shall:
1> if the procedure was not initiated due to beam failure of the PSCell while the SCG is deactivated:
2> suspend SCG transmission for all SRBs, DRBs and, if any, BH RLC channels;
2> reset SCG MAC;
1> stop T304 for the SCG, if running;
1> stop conditional reconfiguration evaluation for CPC, CPA, or subsequent CPAC, if configured;
1> stop conditional reconfiguration evaluation for each CHO configuration that includes condExecutionCondPSCell, if configured;
1> if the UE is in (NG)EN-DC:
2> initiate transmission of the SCGFailureInformationNR message as specified in TS 36.331 [10], clause 5.6.13a.
1> else:
2> initiate transmission of the SCGFailureInformation message in accordance with 5.7.3.5.

## 5.7.3.3 Failure type determination for (NG)EN-DC

The UE shall set the SCG failure type as follows:
1> if the UE initiates transmission of the SCGFailureInformationNR message due to T310 expiry:
2> set the failureType as t310-Expiry;
1> else if the UE initiates transmission of the SCGFailureInformationNR message due to T312 expiry:
2> set the failureType as any value and set the failureType-v1610 as t312-Expiry;
1> else if the UE initiates transmission of the SCGFailureInformationNR message to provide reconfiguration with sync failure information for an SCG:
2> set the failureType as synchReconfigFailureSCG;
1> else if the UE initiates transmission of the SCGFailureInformationNR message to provide random access problem indication from SCG MAC:
2> if the random access procedure was initiated for beam failure recovery:
3> set the failureType as randomAccessProblem and set the failureType-v1610 as beamFailureRecoveryFailure;
2> else:
3> set the failureType as randomAccessProblem;
1> else if the UE initiates transmission of the SCGFailureInformationNR message to provide indication from SCG RLC that the maximum number of retransmissions has been reached:
2> set the failureType as rlc-MaxNumRetx;
1> else if the UE initiates transmission of the SCGFailureInformationNR message due to SRB3 integrity check failure:
2> set the failureType as srb3-IntegrityFailure;
1> else if the UE initiates transmission of the SCGFailureInformationNR message due to Reconfiguration failure of NR RRC reconfiguration message:
2> set the failureType as scg-reconfigFailure;
1> else if the UE initiates transmission of the SCGFailureInformationNR message due to consistent uplink LBT failures:
2> set the failureType as any value and set the failureType-v1610 as scg-lbtFailure;
1> else if connected as an IAB-node and the SCGFailureInformationNR is initiated due to the reception of a BH RLF indication on BAP entity from the SCG:
2> set the failureType as any value and set failureType-v1610 as bh-RLF.
1> else if the UE initiates transmission of the SCGFailureInformationNR message due to beam failure of the PSCell while the SCG is deactivated:
2> set the failureType as any value and set failureType-v1610 as beamFailure.

## 5.7.3.4 Setting the contents of MeasResultSCG-Failure

The UE shall set the contents of the MeasResultSCG-Failure as follows:
1> for each MeasObjectNR configured on NR SCG for which a measId is configured and measurement results are available:
2> include an entry in measResultPerMOList;
2> if there is a measId configured with the MeasObjectNR and a reportConfig which has rsType set to ssb:
3> set ssbFrequency to the value indicated by ssbFrequency as included in the MeasObjectNR;
2> if there is a measId configured with the MeasObjectNR and a reportConfig which has rsType set to csi-rs:
3> set refFreqCSI-RS to the value indicated by refFreqCSI-RS as included in the associated measurement object;
2> if a serving cell is associated with the MeasObjectNR:
3> set measResultServingCell to include the available quantities of the concerned cell and in accordance with the performance requirements in TS 38.133 [14];
2> set the measResultNeighCellList to include the best measured cells, ordered such that the best cell is listed first, and based on measurements collected up to the moment the UE detected the failure, and set its fields as follows;
3> ordering the cells with sorting as follows:
4> based on SS/PBCH block if SS/PBCH block measurement results are available and otherwise based on CSI-RS;
4> using RSRP if RSRP measurement results are available, otherwise using RSRQ if RSRQ measurement results are available, otherwise using SINR;
3> for each neighbour cell included:
4> include the optional fields that are available.
3> if the UE supports SCG failure information for mobility robustness optimization for conditional PSCell change, for each neighbour cell, if any, included in measResultSCG-Failure:
4> if the neighbour cell is one of the candidate cells for which the reconfigurationWithSync is included in the secondaryCellGroup in the MCG VarConditionalReconfig (for inter-SN CPC in NR-DC) or SCG VarConditionalReconfig (for intra-SN CPC) at the moment of the detected SCG failure (radio link failure at PSCell or PSCell change failure):
5> if the first entry of condExecutionCond or condExecutionCondSCG associated to the neighbour cell corresponds to a fulfilled execution condition at the moment of SCG failure; or
5> if the second entry of condExecutionCond or condExecutionCondSCG associated to the neighbour cell, if available, corresponds to a fulfilled execution condition at the moment of SCG failure:
6> set firstTriggeredEvent to the execution condition condFirstEvent corresponding to the first entry of condExecutionCond or condExecutionCondSCG associated to the neighbour cell or to the execution condition condSecondEvent corresponding to the second entry of condExecutionCond or condExecutionCondSCG associated to the neighbour cell, whichever execution condition was fulfilled first in time;
6> set timeBetweenEvents to the elapsed time between the point in time of fulfilling the condition in condExecutionCond or condExecutionCondSCG associated to the neighbour cell that was fulfilled first in time, and the point in time of fulfilling the condition in condExecutionCond or condExecutionCondSCG associated to the neighbour cell that was fulfilled second in time, if both the first execution condition corresponding to the first entry and the second execution condition corresponding to the second entry in the condExecutionCond or condExecutionCondSCG associated to the neighbour cell were fulfilled;
NOTE: The measured quantities are filtered by the L3 filter as configured in the mobility measurement configuration. The measurements are based on the time domain measurement resource restriction, if configured. Exclude-listed cells are not required to be reported.
1> if available, set the locationInfo as in 5.3.3.7 according to the otherConfig associated with the NR SCG.

## 5.7.3.5 Actions related to transmission of SCGFailureInformation message

The UE shall set the contents of the SCGFailureInformation message as follows:
1> if the UE initiates transmission of the SCGFailureInformation message due to T310 expiry:
2> set the failureType as t310-Expiry;
1> else if the UE initiates transmission of the SCGFailureInformation message due to T312 expiry:
2> set the failureType as other and set the failureType-v1610 as t312-Expiry;
1> else if the UE initiates transmission of the SCGFailureInformation message to provide reconfiguration with sync failure information for an SCG:
2> set the failureType as synchReconfigFailureSCG;
1> else if the UE initiates transmission of the SCGFailureInformation message to provide random access problem indication from SCG MAC:
2> if the random access procedure was initiated for beam failure recovery:
3> set the failureType as other and set the failureType-v1610 as beamFailureRecoveryFailure;
2> else:
3> set the failureType as randomAccessProblem;
1> else if the UE initiates transmission of the SCGFailureInformation message to provide indication from SCG RLC that the maximum number of retransmissions has been reached:
2> set the failureType as rlc-MaxNumRetx;
1> else if the UE initiates transmission of the SCGFailureInformation message due to SRB3 IP check failure:
2> set the failureType as srb3-IntegrityFailure;
1> else if the UE initiates transmission of the SCGFailureInformation message due to Reconfiguration failure of NR RRC reconfiguration message:
2> set the failureType as scg-reconfigFailure;
1> else if the UE initiates transmission of the SCGFailureInformation message due to consistent uplink LBT failures:
2> set the failureType as other and set the failureType-v1610 as scg-lbtFailure;
1> else if connected as an IAB-node and the SCGFailureInformation is initiated due to the reception of a BH RLF indication on BAP entity from the SCG:
2> set the failureType as other and set failureType-v1610 as bh-RLF;
1> else if the UE initiates transmission of the SCGFailureInformation message due to beam failure of the PSCell while the SCG is deactivated:
2> set the failureType as other and set failureType-v1610 as beamFailure;
1> include and set MeasResultSCG-Failure in accordance with 5.7.3.4;
1> for each MeasObjectNR configured by a MeasConfig associated with the MCG, and for which measurement results are available:
2> include an entry in measResultFreqList;
2> if there is a measId configured with the MeasObjectNR and a reportConfig which has rsType set to ssb:
3> set ssbFrequency in measResultFreqList to the value indicated by ssbFrequency as included in the MeasObjectNR;
2> if there is a measId configured with the MeasObjectNR and a reportConfig which has rsType set to csi-rs:
3> set refFreqCSI-RS in measResultFreqList to the value indicated by refFreqCSI-RS as included in the associated measurement object;
2> if a serving cell is associated with the MeasObjectNR:
3> set measResultServingCell in measResultFreqList to include the available quantities of the concerned cell and in accordance with the performance requirements in TS 38.133 [14];
2> set the measResultNeighCellList in measResultFreqList to include the best measured cells, ordered such that the best cell is listed first, and based on measurements collected up to the moment the UE detected the failure, and set its fields as follows;
3> ordering the cells with sorting as follows:
4> based on SS/PBCH block if SS/PBCH block measurement results are available and otherwise based on CSI-RS;
4> using RSRP if RSRP measurement results are available, otherwise using RSRQ if RSRQ measurement results are available, otherwise using SINR;
3> if the UE supports SCG failure information for mobility robustness optimization for conditional PSCell change or addition or if the UE supports SCG failure information for mobility robustness optimization for CHO with candidate SCG(s), for each neighbour cell, if any, included in measResultListNR in measResultFreqList:
4> if the neighbour cell is one of the candidate cells for which the reconfigurationWithSync is included in the secondaryCellGroup in the MCG VarConditionalReconfig (for CPA or inter-SN CPC in NR-DC) or SCG VarConditionalReconfig (for intra-SN CPC) at the moment of the detected SCG failure (radio link failure at PSCell or PSCell change or addition failure):
5> if the first entry of condExecutionCond or condExecutionCondSCG associated to the neighbour cell corresponds to a fulfilled execution condition at the moment of SCG failure; or
5> if the second entry of condExecutionCond or condExecutionCondSCG associated to the neighbour cell, if available, corresponds to a fulfilled execution condition at the moment of SCG failure:
6> set firstTriggeredEvent to the execution condition condFirstEvent corresponding to the first entry of condExecutionCond or condExecutionCondSCG associated to the neighbour cell or to the execution condition condSecondEvent corresponding to the second entry of condExecutionCond or condExecutionCondSCG associated to the neighbour cell, whichever execution condition was fulfilled first in time;
6> set timeBetweenEvents to the elapsed time between the point in time of fulfilling the condition in condExecutionCond or condExecutionCondSCG associated to the neighbour cell that was fulfilled first in time, and the point in time of fulfilling the condition in condExecutionCond or condExecutionCondSCG associated to the neighbour cell that was fulfilled second in time, if both the first execution condition corresponding to the first entry and the second execution condition corresponding to the second entry in the condExecutionCond or condExecutionCondSCG associated to the neighbour cell were fulfilled;
3> if the UE supports SCG failure information for mobility robustness optimization for CHO with candidate SCG(s), for each neighbour cell, if any, included in measResultListNR in measResultFreqList:
4> if the neighbour cell is one of the candidate cells for which the reconfigurationWithSync is associated with both condExecutionCond and condExecutionCondPSCell in the MCG VarConditionalReconfig at the moment of the detected SCG failure (radio link failure at PSCell or PSCell change or addition failure):
5> if the first entry of condExecutionCond associated to the neighbour cell corresponds to a fulfilled execution condition at the moment of SCG failure; or
5> if the second entry of condExecutionCond associated to the neighbour cell, if available, corresponds to a fulfilled execution condition at the moment of SCG failure:
6> set firstTriggeredEvent to the execution condition condFirstEvent corresponding to the first entry of condExecutionCond associated to the neighbour cell or to the execution condition condSecondEvent corresponding to the second entry of condExecutionCond associated to the neighbour cell, whichever execution condition was fulfilled first in time;
6> set timeBetweenEvents to the elapsed time between the point in time of fulfilling the condition in condExecutionCond associated to the neighbour cell that was fulfilled first in time, and the point in time of fulfilling the condition in condExecutionCond associated to the neighbour cell that was fulfilled second in time, if both the first execution condition corresponding to the first entry and the second execution condition corresponding to the second entry in the condExecutionCond associated to the neighbour cell were fulfilled;
3> for each neighbour cell included:
4> include the optional fields that are available.
NOTE 1: The measured quantities are filtered by the L3 filter as configured in the mobility measurement configuration. The measurements are based on the time domain measurement resource restriction, if configured. Exclude-listed cells are not required to be reported.
NOTE 2: Field measResultSCG-Failure is used to report available results for NR frequencies the UE is configured to measure by SCG RRC signalling.
1> for each entry of condReconfigList in the MCG VarConditionalReconfig including both condExecutionCond and condExecutionCondPSCell, include an entry in cho-WithCandidateSCGInfoList and set the values as follows:
2> if all triggering events of both condExecutionCond and condExecutionCondPSCell of the concerned entry of condReconfigList are fulfilled:
3> set firstFulfilledConfig to cho if condExecutionCond was fulfilled first or cpac if condExecutionCondPSCell was fulfilled first;
3> set timeBetweenFulfillment to the elapsed time between the fulfillments of the last triggering events of the two execution conditions;
2> else if all triggering events of only one of the condExecutionCond or condExecutionCondPSCell of the concerned entry of condReconfigList is fulfilled:
3> set firstFulfilledConfig to cho or cpac, whichever was fulfilled;
3> set timeBetweenLastFulfillmentAndFailure to the elapsed time between the point in time of fulfilling the last triggering event of the fulfilled execution condition and the SCG radio link failure;
2> if all triggering events of any of condExecutionCond and condExecutionCondPSCell are fulfilled:
3> set the pCellId to the global cell identity and tracking area code, if available, and otherwise the physical cell identity and carrier frequency, of the target candidate PCell stored in the condRRCReconfig of the concerned entry of condReconfigList;
3> set the psCellId to the global cell identity and tracking area code, if available, and otherwise the physical cell identity and carrier frequency, of the target candidate PSCell stored in the condRRCReconfig of the concerned entry of condReconfigList;
1> if available, set the locationInfo as in 5.3.3.7 according to the otherConfig associated with the NR MCG.
1> if the UE supports SCG failure report for mobility robustness optimization or SCG failure report for CPAC or if the UE supports SCG failure for mobility robustness optimization for subsequent CPAC:
2> if the failureType is set to synchReconfigFailureSCG; or
2> if the failureType is set to randomAccessProblem and the SCG failure was declared while T304 was running:
3> set perRAInfoList to indicate the performed random access procedure related information as specified in 5.7.10.5.
3> set the failedPSCellId to the physical cell identity and carrier frequency of the target PSCell of the failed PSCell change or failed PSCell addition;
3> set the timeSCGFailure to the elapsed time since the last execution of RRCReconfiguration message including the reconfigurationWithSync for the SCG until declaring the SCG failure;
3> if the last RRCReconfiguration message including the reconfigurationWithSync for the PSCell change was received to enter the PSCell in which the SCG failure was declared:
4> if the failure occurred during a subsequent CPC execution:
5> set the previousPSCellId to the physical cell identity and carrier frequency of the source PSCell associated to the last execution of RRCReconfiguration message including reconfigurationWithSync for the SCG;
4> else:
5> set the previousPSCellId to the physical cell identity and carrier frequency of the source PSCell associated to the last received RRCReconfiguration message including reconfigurationWithSync for the SCG;
2> else:
3> set the failedPSCellId to the physical cell identity and carrier frequency of the PSCell in which the SCG failure was declared;
3> set the timeSCGFailure to the elapsed time since the last execution of RRCReconfiguration message including the reconfigurationWithSync for the SCG until declaring the SCG failure;
3> if the last RRCReconfiguration message including the reconfigurationWithSync for the PSCell change was received to enter the PSCell in which the SCG failure was declared:
4> if the failure occurred after a subsequent CPC execution and if the UE supports SCG failure for mobility robustness optimization for subsequent CPAC:
5> set the previousPSCellId to the physical cell identity and carrier frequency of the source PSCell associated to the last execution of RRCReconfiguration message including reconfigurationWithSync for the SCG;
4> else:
5> set the previousPSCellId to the physical cell identity and carrier frequency of the source PSCell associated to the last received RRCReconfiguration message including reconfigurationWithSync for the SCG;
1> release successPSCell-Config configured by the source PSCell, if available.
The UE shall submit the SCGFailureInformation message to lower layers for transmission.

