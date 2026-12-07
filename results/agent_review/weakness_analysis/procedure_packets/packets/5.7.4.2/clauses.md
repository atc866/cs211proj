# TS 38.331 v19.3.0 — 5.7.4.2 Initiation

## 5 Procedures



## 5.7 Other



## 5.7.4 UE Assistance Information



## 5.7.4.1 General

Figure 5.7.4.1-1: UE Assistance Information
The purpose of this procedure is for the UE to inform the network of:
- its delay budget report carrying desired increment/decrement in the connected mode DRX cycle length; or
- its overheating assistance information; or
- its IDC assistance information; or
- its preference on DRX parameters for power saving, and its preference on cell DTX/DRX related parameters; or
- its preference on the maximum aggregated bandwidth for power saving; or
- its preference on the maximum number of secondary component carriers for power saving; or
- its preference on the maximum number of MIMO layers for power saving; or
- its preference on the minimum scheduling offset for cross-slot scheduling for power saving; or
- its preference on the RRC state; or
- configured grant assistance information for NR sidelink communication; or
- its preference in being provisioned with reference time information; or
- its preference for FR2 UL gap; or
- its preference to transition out of RRC_CONNECTED state for MUSIM operation; or
- its preference on the MUSIM gaps; or
- its preference on the MUSIM gap priority; or
- its preference on keeping the colliding MUSIM gaps; or
- its preference on the MUSIM temporary capability restriction; or
- its relaxation state for RLM measurements; or
- its relaxation state for BFD measurements; or
- availability of data and/or signalling mapped to radio bearers which are not configured for SDT; or
- its preference for the SCG to be deactivated; or
- availability of uplink data to transmit for a DRB for which there is no MCG RLC bearer while the SCG is deactivated; or
- change of its fulfilment status for RRM measurement relaxation criterion; or
- service link (specified in TS 38.300 [2]) propagation delay difference between serving cell and neighbour cell(s); or
- its preference on multi-Rx operation for FR2; or
- availability of flight path information for Aerial UE operation; or
- UL traffic information; or
- the information of the relay UE(s) with which it connects via a non-3GPP connection for MP; or
- configured grant assistance information for NR sidelink positioning; or
- its preference for gap occasion cancellation (specified in clause 10.6 in TS 38.213 [13]) ratio; or
- its preference on time offset for LP-WUS monitoring; or
- applicability of configurations subject to the applicability determination procedure; or
- its preference to be configured with or stop being configured with radio resources to perform UE-side data collection; or
- its assistance information related to logging of measurements for network-side data collection; or
- closest reference location information for assisted SMTC and measurement gap configuration in RRC_CONNECTED state; or
- its preference on L3 fast beam sweeping operation.

## 5.7.4.2 Initiation

A UE capable of providing delay budget report in RRC_CONNECTED may initiate the procedure in several cases, including upon being configured to provide delay budget report and upon change of delay budget preference.
A UE capable of providing overheating assistance information in RRC_CONNECTED may initiate the procedure if it was configured to do so, upon detecting internal overheating, or upon detecting that it is no longer experiencing an overheating condition.
A UE capable of providing IDC assistance information in RRC_CONNECTED may initiate the procedure if it was configured to do so, upon detecting IDC problem if the UE did not transmit an IDC assistance information since it was configured to provide IDC indications, or upon change of IDC problem information.
A UE capable of providing its preference on DRX parameters of a cell group for power saving or its preference on cell DTX/DRX related parameters in RRC_CONNECTED may initiate the procedure in several cases, if it was configured to do so, including upon having a preference on DRX parameters or cell DTX/DRX related parameters and upon change of its preference on DRX parameters or cell DTX/DRX related parameters.
A UE capable of providing its preference on the maximum aggregated bandwidth of a cell group for power saving in RRC_CONNECTED may initiate the procedure in several cases, if it was configured to do so, including upon having a maximum aggregated bandwidth preference and upon change of its maximum aggregated bandwidth preference.
A UE capable of providing its preference on the maximum number of secondary component carriers of a cell group for power saving in RRC_CONNECTED may initiate the procedure in several cases, if it was configured to do so, including upon having a maximum number of secondary component carriers preference and upon change of its maximum number of secondary component carriers preference.
A UE capable of providing its preference on the maximum number of MIMO layers of a cell group for power saving in RRC_CONNECTED may initiate the procedure in several cases, if it was configured to do so, including upon having a maximum number of MIMO layers preference and upon change of its maximum number of MIMO layers preference.
A UE capable of providing its preference on the minimum scheduling offset for cross-slot scheduling of a cell group for power saving in RRC_CONNECTED may initiate the procedure in several cases, if it was configured to do so, including upon having a minimum scheduling offset preference and upon change of its minimum scheduling offset preference.
A UE capable of providing assistance information to transition out of RRC_CONNECTED state may initiate the procedure if it was configured to do so, upon determining that it prefers to transition out of RRC_CONNECTED state, or upon change of its preferred RRC state.
A UE capable of providing configured grant assistance information for NR sidelink communication in RRC_CONNECTED may initiate the procedure in several cases, including upon being configured to provide traffic pattern information and upon change of traffic patterns.
A UE capable of providing an indication of its preference in being provisioned with reference time information may initiate the procedure upon being configured to provide this indication, or if it was configured to provide this indication and upon change of its preference.
A UE capable of providing an indication of its preference in FR2 UL gap may initiate the procedure if it was configured to do so, upon detecting the need of FR2 UL gap activation/deactivation.
A UE capable of providing MUSIM assistance information for gap preference may initiate the procedure if it was configured to do so, upon determining it needs the gaps, or upon change of the gap preference information.
A UE capable of providing MUSIM assistance information for gap priority preference and/or preference to keep the colliding MUSIM gaps may initiate the procedure if it was configured to do so, upon determining it has gap priority preference information and/or it has preference to keep the colliding MUSIM gaps.
A UE capable of providing MUSIM assistance information for leave indication may initiate the procedure if it was configured to do so upon determining that it needs to leave RRC_CONNECTED state.
A UE capable of providing MUSIM assistance information for temporary capability restriction may initiate the procedure if it was configured to do so, upon determining it has temporary capability restriction or upon determining the removal of the capability restriction.
A UE capable of relaxing its RLM measurements of a cell group in RRC_CONNECTED state shall initiate the procedure for providing an indication of its relaxation state for RLM measurements upon being configured to do so, and upon change of its relaxation state for RLM measurements in RRC_CONNECTED state.
A UE capable of relaxing its BFD measurements in serving cells of a cell group in RRC_CONNECTED shall initiate the procedure for providing an indication of its relaxation state for BFD measurements upon being configured to do so, and upon change of its relaxation state for BFD measurements in RRC_CONNECTED state.
A UE capable of SDT initiates this procedure when data and/or signalling mapped to radio bearers that are not configured for SDT becomes available during SDT (i.e. while SDT procedure is ongoing).
A UE capable of providing its preference for SCG deactivation may initiate the procedure if it was configured to do so, upon determining that it prefers or does no more prefer the SCG to be deactivated.
A UE that has uplink data to transmit for a DRB for which there is no MCG RLC bearer while the SCG is deactivated shall initiate the procedure.
A UE capable of providing an indication of fulfilment of the RRM measurement relaxation criterion in connected mode may initiate the procedure if it was configured to do so, upon change of its fulfilment status for RRM measurement relaxation criterion for connected mode.
A UE capable of providing service link propagation delay difference between serving cell and neighbour cell(s) shall initiate the procedure upon being configured to do so, and upon determining that service link propagation delay difference between serving cell and a neighbour cell has changed more than threshPropDelayDiff compared with the last reported value.
A UE capable of providing an indication of its preference on multi-Rx operation for FR2 may initiate the procedure if it was configured to do so, upon detecting having a preference on multi-Rx operation for FR2 and upon change of its preference on multi-Rx operation for FR2.
A UE capable of indicating the availability of flight path information may initiate the procedure, if it was configured to do so, upon determining that an initial or updated flight path information is available.
A UE capable of providing UL traffic information shall initiate the procedure when this information is available upon being configured to do so, and upon change of UL traffic information.
A UE capable of N3C remote UE operation initiates the procedure upon being configured to report relay UE information on the available non-3GPP connection(s), and upon change of its available non-3GPP connection(s).
A UE capable of providing configured grant assistance information including SL-PRS transmission periodicity, priority, bandwidth and delay budget for NR sidelink positioning in RRC_CONNECTED may initiate the procedure.
A UE capable of providing UE's preference for gap occasion cancellation ratio initiates the procedure upon being configured to do so when the UE has a preference for gap occasion cancellation ratio, or upon change of its preference.
A UE capable of providing its preference on time offset for LP-WUS monitoring may initiate the procedure in several cases, including upon being configured to provide its preference on time offset for LP-WUS monitoring and upon change of its preference on time offset for LP-WUS monitoring.
A UE capable of applicability reporting based on inference configuration provided via CSI-ReportConfig or based on inference related parameter configuration provided via OtherConfig may initiate the procedure if it was configured with configurations subject to the applicability determination procedure (i.e. CSI report configurations including csi-InferencePrediction or, if disableApplicabilityCSI-ReportConfig in applicabilityReportConfig is not configured, including configurationForBM-PredictionAndDataCollection with reportQuantity-r19 set to p-CRI or p-SSB-Index or p-CRI-RSRP or p-SSB-Index-RSRP, or ApplicabilitySetConfigCSI configurations), upon determining that the applicability of a configuration subject to the applicability determination procedure changed from inapplicable to applicable. A UE capable of applicability reporting based on inference configuration provided via CSI-ReportConfig or based on inference related parameter configuration provided via OtherConfig shall initiate the procedure if it was configured with configurations subject to the applicability determination procedure, upon determining that the applicability of a configuration subject to the applicability determination procedure changed from applicable to inapplicable.
A UE capable of UE-side data collection and providing its preference to be configured with or stop being configured with radio resources to perform UE-side data collection may initiate the procedure if it was configured to do so, upon determining that it prefers to perform UE-side data collection, or upon determining a list of preferred radio resource configurations for UE-side data collection, or upon determining a list of radio resource configurations for which it prefers to stop UE-side data collection.
A UE capable of logging measurements for network-side data collection shall initiate the procedure if it was configured to do so, upon determining that it has entered a low power state, or upon determining that the memory reserved for the logging of radio measurements for network-side data collection has become full.
A UE capable of logging measurements for network-side data collection and of providing a data availability indication based on a memory threshold shall initiate the procedure if it was configured to do so, upon determining that the amount of logged data related to radio measurements for network-side data collection reached a configured memory threshold.
A UE capable of providing closest reference location information for assisted SMTC and measurement gap configuration in RRC_CONNECTED state shall initiate the procedure upon being configured to do so, and upon determining that the closest reference location(s) have changed compared with the last reported values.
A UE capable of providing its preference on L3 fast beam sweeping operation may initiate the procedure if it was configured to do so, upon determining it has a preference on L3 fast beam sweeping operation, or upon change of its preference on L3 fast beam sweeping operation.
Upon initiating the procedure, the UE shall:
1> if configured to provide delay budget report:
2> if the UE did not transmit a UEAssistanceInformation message with delayBudgetReport since it was configured to provide delay budget report; or
2> if the current delay budget is different from the one indicated in the last transmission of the UEAssistanceInformation message including delayBudgetReport and timer T342 is not running:
3> start or restart timer T342 with the timer value set to the delayBudgetReportingProhibitTimer;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide a delay budget report;
1> if configured to provide overheating assistance information:
2> if the overheating condition has been detected and T345 is not running; or
2> if the current overheating assistance information is different from the one indicated in the last transmission of the UEAssistanceInformation message including overheatingAssistance and timer T345 is not running:
3> start timer T345 with the timer value set to the overheatingIndicationProhibitTimer;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide overheating assistance information;
1> if configured to provide IDC assistance information based on candidateServingFreqListNR included in idc-AssistanceConfig of a cell group:
2> if the UE did not transmit a UEAssistanceInformation message with idc-Assistance since it was configured to provide IDC assistance information:
3> if on one or more frequencies included in candidateServingFreqListNR, the UE is experiencing IDC problems that it cannot solve by itself; or
3> if on one or more supported UL CA or NR-DC combination comprising of carrier frequencies included in candidateServingFreqListNR, the UE is experiencing IDC problems that it cannot solve by itself:
4> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide FDM IDC assistance information including a list of affected frequencies and/or frequency combinations;
2> else if the current idc-Assistance information for the cell group is different from the one indicated in the last transmission of the UEAssistanceInformation message:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide IDC FDM assistance information including a list of affected frequencies and/or frequency combinations;
1> if configured to provide IDC assistance information based on idc-FDM-AssistanceConfig included in idc-AssistanceConfig of a cell group:
2> if the UE did not transmit a UEAssistanceInformation message with idc-FDM-Assistance since it was configured to provide IDC assistance information:
3> if on one or more frequency ranges included in candidateServingFreqRangeListNR, the UE is experiencing IDC problems that it cannot solve by itself; or
3> if on one or more supported UL CA or NR-DC combination comprising of frequency ranges included in candidateServingFreqRangeListNR, the UE is experiencing IDC problems that it cannot solve by itself:
4> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide IDC enhanced FDM assistance information including a list of affected frequency ranges and/or frequency range combinations;
2> else if the current idc-FDM-Assistance information for the cell group is different from the one indicated in the last transmission of the UEAssistanceInformation message:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide IDC enhanced FDM assistance information including a list of affected frequency ranges and/or frequency range combinations;
1> if configured to provide IDC assistance information based on idc-TDM-AssistanceConfig included in idc-AssistanceConfig of a cell group:
2> if the UE did not transmit a UEAssistanceInformation message with idc-TDM-Assistance since it was configured to provide IDC assistance information:
3> if on one or more frequencies included in candidateServingFreqListNR or frequency ranges included in candidateServingFreqRangeListNR, the UE is experiencing IDC problems that it cannot solve by itself; or
3> if on one or more supported UL CA or NR-DC combination comprising of carrier frequencies included in candidateServingFreqListNR or frequency ranges included in candidateServingFreqRangeListNR, the UE is experiencing IDC problems that it cannot solve by itself:
4> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide IDC TDM assistance information;
2> else if the current idc-TDM-Assistance information for the cell group is different from the one indicated in the last transmission of the UEAssistanceInformation message:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide IDC TDM assistance information;
NOTE 1: The term "IDC problems" refers to interference issues applicable across several subframes/slots where not necessarily all the subframes/slots are affected.
NOTE 2: For the frequencies or frequency range(s) on which a serving cell or serving cells is configured that is activated, IDC problems consist of interference issues that the UE cannot solve by itself, during either active data exchange or upcoming data activity which is expected in up to a few hundred milliseconds.
For frequencies or frequency range(s) on which a SCell or SCells is configured that is deactivated, reporting IDC problems indicates an anticipation that the activation of the SCell or SCells would result in interference issues that the UE would not be able to solve by itself.
For a non-serving frequency or frequency range(s), reporting IDC problems indicates an anticipation that if the non-serving frequency or frequencies or frequency range(s) became a serving frequency or serving frequencies or frequency range(s) then this would result in interference issues that the UE would not be able to solve by itself.
1> if configured to provide its preference on DRX parameters of a cell group for power saving and its preference on cell DTX/DRX related parameters:
2> if the UE has a preference on DRX parameters of the cell group or cell DTX/DRX parameters and the UE did not transmit a UEAssistanceInformation message with drx-Preference for the cell group since it was configured to provide its preference on DRX parameters of the cell group for power saving and cell DTX/DRX parameters; or
2> if the current drx-Preference information for the cell group is different from the one indicated in the last transmission of the UEAssistanceInformation message including drx-Preference for the cell group and timer T346a associated with the cell group is not running:
3> start the timer T346a with the timer value set to the drx-PreferenceProhibitTimer of the cell group;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the current drx-Preference;
1> if configured to provide its preference on the maximum aggregated bandwidth of a cell group for power saving:
2> if the UE has a preference on the maximum aggregated bandwidth of the cell group and the UE did not transmit a UEAssistanceInformation message with maxBW-Preference and/or maxBW-PreferenceFR2-2 for the cell group since it was configured to provide its preference on the maximum aggregated bandwidth of the cell group for power saving; or
2> if the current maxBW-Preference and/or maxBW-PreferenceFR2-2 information for the cell group is different from the one indicated in the last transmission of the UEAssistanceInformation message including maxBW-Preference and/or maxBW-PreferenceFR2-2 for the cell group and timer T346b associated with the cell group is not running:
3> start the timer T346b with the timer value set to the maxBW-PreferenceProhibitTimer of the cell group;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the current maxBW-Preference and/or maxBW-PreferenceFR2-2;
1> if configured to provide its preference on the maximum number of secondary component carriers of a cell group for power saving:
2> if the UE has a preference on the maximum number of secondary component carriers of the cell group and the UE did not transmit a UEAssistanceInformation message with maxCC-Preference for the cell group since it was configured to provide its preference on the maximum number of secondary component carriers of the cell group for power saving; or
2> if the current maxCC-Preference information for the cell group is different from the one indicated in the last transmission of the UEAssistanceInformation message including maxCC-Preference for the cell group and timer T346c associated with the cell group is not running:
3> start the timer T346c with the timer value set to the maxCC-PreferenceProhibitTimer of the cell group;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the current maxCC-Preference;
1> if configured to provide its preference on the maximum number of MIMO layers of a cell group for power saving:
2> if the UE has a preference on the maximum number of MIMO layers of the cell group and the UE did not transmit a UEAssistanceInformation message with maxMIMO-LayerPreference and/or maxMIMO-LayerPreferenceFR2-2 for the cell group since it was configured to provide its preference on the maximum number of MIMO layers of the cell group for power saving; or
2> if the current maxMIMO-LayerPreference and/or maxMIMO-LayerPreferenceFR2-2 information for the cell group is different from the one indicated in the last transmission of the UEAssistanceInformation message including maxMIMO-LayerPreference and/or maxMIMO-LayerPreferenceFR2-2 for the cell group and timer T346d associated with the cell group is not running:
3> start the timer T346d with the timer value set to the maxMIMO-LayerPreferenceProhibitTimer of the cell group;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the current maxMIMO-LayerPreference and/or maxMIMO-LayerPreferenceFR2-2;
1> if configured to provide its preference on the minimum scheduling offset for cross-slot scheduling of a cell group for power saving:
2> if the UE has a preference on the minimum scheduling offset for cross-slot scheduling of the cell group and the UE did not transmit a UEAssistanceInformation message with minSchedulingOffsetPreference and/or minSchedulingOffsetPreferenceExt for the cell group since it was configured to provide its preference on the minimum scheduling offset for cross-slot scheduling of the cell group for power saving; or
2> if the current minSchedulingOffsetPreference and/or minSchedulingOffsetPreferenceExt information for the cell group is different from the one indicated in the last transmission of the UEAssistanceInformation message including minSchedulingOffsetPreference and/or minSchedulingOffsetPreferenceExt for the cell group and timer T346e associated with the cell group is not running:
3> start the timer T346e with the timer value set to the minSchedulingOffsetPreferenceProhibitTimer of the cell group;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the current minSchedulingOffsetPreference and/or minSchedulingOffsetPreferenceExt;
1> if configured to provide its release preference and timer T346f is not running:
2> if the UE determines that it would prefer to transition out of RRC_CONNECTED state; or
2> if the UE is configured with connectedReporting and the UE determines that it would prefer to revert an earlier indication to transition out of RRC_CONNECTED state:
3> start timer T346f with the timer value set to the releasePreferenceProhibitTimer;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the release preference;
1> if configured to provide configured grant assistance information for NR sidelink communication:
2> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide configured grant assistance information for NR sidelink communication;
1> if configured to provide preference in being provisioned with reference time information:
2> if the UE did not transmit a UEAssistanceInformation message with referenceTimeInfoPreference since it was configured to provide preference; or
2> if the UE's preference changed from the last time UE initiated transmission of the UEAssistanceInformation message including referenceTimeInfoPreference:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide preference in being provisioned with reference time information.
1> if configured to provide its preference on FR2 UL gap:
2> if the UE did not transmit a UEAssistanceInformation message with ul-GapFR2-Preference since it was configured to provide its preference on FR2 UL gap information:
3> if the UE has a preference on FR2 UL gap activation/deactivation:
4> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide FR2 UL gap preference;
2> else if the current FR2 UL gap preference is different from the one indicated in the last transmission of the UEAssistanceInformation message:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide FR2 UL gap preference.
1> if configured to provide MUSIM assistance information for leaving RRC_CONNECTED:
2> if the UE needs to leave RRC_CONNECTED state and the timer T346g is not running:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide MUSIM assistance information for leaving RRC_CONNECTED;
3> start the timer T346g with the timer value set to the musim-LeaveWithoutResponseTimer;
1> if configured to provide MUSIM assistance information for gap preference:
2> if configured to provide MUSIM assistance information for gap priority preference:
3> if the UE has a preference on the MUSIM gap(s) and the UE did not transmit a UEAssistanceInformation message with musim-GapPreferenceList and/or musim-GapPriorityPreferenceList and/or musim-GapKeepPreference since it was configured to provide MUSIM assistance information for gap preference and gap priority preference and the timer T346h is not running; or
3> if the current musim-GapPreferenceList and/or musim-GapPriorityPreferenceList and/or musim-GapKeepPreference is different from the one indicated in the last transmission of the UEAssistanceInformation message including musim-GapPreferenceList and/or musim-GapPriorityPreferenceList and/or musim-GapKeepPreference and the timer T346h is not running:
4> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the current musim-GapPreferenceList and/or musim-GapPriorityPreferenceList and/or musim-GapKeepPreference;
4> start the timer T346h with the timer value set to the musim-GapProhibitTimer.
2> else:
3> if the UE has a preference on the MUSIM gap(s) and the UE did not transmit a UEAssistanceInformation message with musim-GapPreferenceList since it was configured to provide MUSIM assistance information for gap preference; or
3> if the current musim-GapPreferenceList is different from the one indicated in the last transmission of the UEAssistanceInformation message including musim-GapPreferenceList and the timer T346h is not running:
4> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the current musim-GapPreferenceList;
4> start the timer T346h with the timer value set to the musim-GapProhibitTimer.
NOTE 3: The UE does not need to initiate transmission of the UEAssistanceInformation message if the difference between the current musim-GapPreferenceList and the last transmission of the UEAssistanceInformation message including musim-GapPreferenceList is only due to removal of an ended aperiodic gap.
1> if configured to provide MUSIM assistance information for temporary capability restriction:
2> if the UE has temporary capability restriction on the current configuration and timer T348 is not running:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the current musim-Cell-SCG-ToRelease and/or musim-CellToAffectList;
3> start the timer T348 with the timer value set to the musim-WaitTimer.
2> if the UE has temporary capability restriction on the combination(s) of bands comprising of band(s) included in musim-CandidateBandList or if the UE has temporary capability restriction on the maximum CC number, and the UE did not transmit a UEAssistanceInformation message with musim-AffectedBandsList and/or musim-AvoidedBandsList and/or musim-MaxCC since it was configured to provide MUSIM assistance information for temporary capability restriction and timer T346n is not running; or
2> if the current musim-AffectedBandsList and/or musim-AvoidedBandsList and/or musim-MaxCC is different from the one indicated in the last transmission of the UEAssistanceInformation message including musim-CapRestriction and timer T346n is not running:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the current musim-AffectedBandsList and/or musim-AvoidedBandsList and/or musim-MaxCC;
3> start the timer T346n with the timer value set to the musim-ProhibitTimer.
2> if the UE is configured to provide the measurement gap requirement information of NR target bands and if the current measurement gap requirement information is different from the one indicated in the last transmission of the UEAssistanceInformation message including musim-NeedForGapsInfoNR or RRCReconfigurationComplete message or RRCResumeComplete message including needForGapsInfoNR:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the current musim-NeedForGapsInfoNR;
2> if the UE has included musim-CapRestrictionInd in the RRCSetupComplete message or RRCResumeComplete or RRCReestablishmentComplete message and the temporary capability restriction is not applicable when the UE is configured to provide MUSIM assistance information for temporary capability restriction:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to indicate that there is no temporary capability restriction;
1> if configured to provide the relaxation state of RLM measurements of a cell group and RLM measurement of the cell group is not stopped:
2> if the UE did not transmit a UEAssistanceInformation message with rlm-MeasRelaxationState since it was configured to provide the relaxation state of RLM measurements for the cell group; or
2> if the relaxation state of RLM measurements for the cell group is currently different from the relaxation state reported in the last transmission of the UEAssistanceInformation message including rlm-MeasRelaxationState of the cell group and timer T346j associated with the cell group is not running:
3> start timer T346j with the timer value set to the rlm-RelaxtionReportingProhibitTimer;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the relaxation state of RLM measurements of the cell group;
1> if configured to provide the relaxation state of BFD measurements of serving cells of a cell group and BFD measurement of the cell group is not stopped:
2> if the UE did not transmit a UEAssistanceInformation message with bfd-MeasRelaxationState since it was configured to provide the relaxation state of BFD measurements for the cell group; or
2> if the relaxation state of BFD measurements in any serving cell of the cell group is currently different from the relaxation state reported in the last transmission of the UEAssistanceInformation message including bfd-MeasRelaxationState of the cell group and timer T346k associated with the cell group is not running:
3> start timer T346k with the timer value set to the bfd-RelaxtionReportingProhibitTimer;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the relaxation state of BFD measurements of serving cells of the cell group.
1> if data and/or signalling mapped to radio bearers not configured for SDT becomes available during SDT (i.e. while SDT procedure is ongoing):
2> if the UE did not transmit a UEAssistanceInformation message with nonSDT-DataIndication since the initiation of the current resume procedure for SDT:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide nonSDT-DataIndication.
1> if configured to provide its preference for SCG deactivation and timer T346i is not running;
2> if the UE prefers the SCG to be deactivated and did not transmit a UEAssistanceInformation message with scg-DeactivationPreference since it was configured to provide its SCG deactivation preference; or
2> if the UE preference for SCG deactivation is different from the last indicated scg-DeactivationPreference:
3> start timer T346i with the timer value set to the scg-DeactivationPreferenceProhibitTimer;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the UE preference for SCG deactivation;
1> if the SCG is deactivated, and,
1> the UE has uplink data to send for an SCG RLC entity while the UE previously did not have any uplink data to send for any SCG RLC entity:
2> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to indicate that the UE has uplink data to send for a DRB whose DRB-Identity is not included in any RLC-BearerConfig in the CellGroupConfig associated with the MCG.
1> if configured to send indications of RRM measurement relaxation criterion fulfilment:
2> if the criterion in 5.7.4.4 is met for a period of TSearchDeltaP-StationaryConnected:
3> if the UE did not transmit a UEAssistanceInformation message with rrm-MeasRelaxationFulfilment as true since it was configured to provide indications of RRM measurement relaxation criterion fulfilment; or
3> the last UEAssistanceInformation message indicated the criterion in 5.7.4.4 is not fulfilled with rrm-MeasRelaxationFulfilment as false:
4> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to indicate that the criterion for RRM measurement relaxation for connected mode is fulfilled;
2> else:
3> if the last UEAssistanceInformation message indicated fulfilment of the criterion in 5.7.4.4 with rrm-MeasRelaxationFulfilment as true:
4> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to indicate that the criterion for RRM measurement relaxation for connected mode is not fulfilled.
1> if configured to provide service link propagation delay difference between serving cell and neighbour cell(s);
2> if the UE did not transmit a UEAssistanceInformation message with propagationDelayDifference since it was configured to provide service link propagation delay difference between serving cell and neighbour cell(s); or
2> for any neighbour cell in neighCellInfoList, if the service link propagation delay difference between serving cell and the neighbour cell has changed more than threshPropDelayDiff since the last transmission of the UEAssistanceInformation message including propagationDelayDifference:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide service link propagation delay difference between serving cell and each neighbour cell included in the neighCellInfoList;
1> if configured to provide its preference for multi-Rx operation and timer T346m is not running;
2> if the UE has a preference on multi-Rx operation for FR2 and did not transmit a UEAssistanceInformation message with multiRx-PreferenceFR2 since it was configured to provide its preference on multi-Rx operation; or
2> if the UE has a different preference on multi-Rx operation for FR2 from the last indicated multiRx-PreferenceFR2:
3> start timer T346m with the timer value set to the multiRx-PreferenceReportingConfigFR2ProhibitTimer;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the UE preference for multi-Rx operation for FR2.
1> if configured to indicate the availability of flight path information and the UE has (updated) flight path information available:
2> if the UE had neither provided a flight path information nor indicated the availability of flight path information since last entering RRC_CONNECTED state; or
2> if at least one waypoint or a timestamp corresponding to a waypoint location that was not previously provided since last entering RRC_CONNECTED state is available; or
2> if at least one upcoming waypoint or a timestamp corresponding to a waypoint location that was previously provided since last entering RRC_CONNECTED state is to be removed; or
2> if flightPathUpdateDistanceThr is configured and, for at least one waypoint, the 3D distance between the previously provided location and the new location is more than the distance threshold configured by flightPathUpdateDistanceThr; or
2> if flightPathUpdateTimeThr is configured and, for at least one waypoint, the time difference between the previously provided timestamp and the new timestamp, if available, is more than the time threshold configured by flightPathUpdateTimeThr:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to indicate the availability of flight path information;
NOTE 4: If neither flightPathUpdateDistanceThr nor flightPathUpdateTimeThr is configured, it is up to UE implementation whether to initiate transmission of the UEAssistanceInformation message when updated flight path information is available.
1> if configured to provide UL traffic information:
2> if the UE did not transmit a UEAssistanceInformation message with ul-TrafficInfo since it was configured to provide UL traffic information; or
2> if UL traffic information included in the previous UEAssistanceInformation has changed since the last transmission of the UEAssistanceInformation message containing ul-TrafficInfo for at least one QoS flow for which timer T346l is not running:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide UL traffic information.
NOTE 5: The UE only considers burstArrivalTime to have changed when it changes relative to the periodicity of the Data Burst arrival.
1> if configured to report relay UE information with non-3GPP connection(s):
2> if the UE did not transmit a UEAssistanceInformation message with n3c-relayUE-InfoList since it was configured to report available relay UE information with non-3GPP connection(s); or
2> if the UE has new available non-3GPP connection(s); or
2> if the non-3GPP connection(s) with the reported relay UE(s) is not available:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to report relay UE information with non-3GPP connection(s) included in the n3c-relayUE-InfoList;
1> if configured to provide configured grant assistance information for NR sidelink positioning:
2> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide configured grant assistance information for NR sidelink positioning;
1> if configured to provide its preference for gap occasion cancellation ratio:
2> if the UE has the preference for gap occasion cancellation ratio for at least one measurement gap configuration and if the UE has not transmitted a preference for gap occasion cancellation ratio for this measurement gap configuration in any UEAssistanceInformation message since it was configured to do so; or
2> if the UE's preference for gap occasion cancellation ratio has changed for at least one measurement gap configuration since the last transmission of the UEAssistanceInformation message with gapOccasionCancelRatio and T346o is not running:
3> start or restart the timer T346o with the timer value set to gapOccasionCancelRatioProhibitTimer;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide UE's preference for gap occasion cancellation ratio.
1> if configured to provide its preference on time offset for LP-WUS monitoring of a cell group:
2> if the UE has a preference on time offset for LP-WUS monitoring of the cell group and the UE did not transmit a UEAssistanceInformation message with lpwus-OffsetPreference for the cell group since it was configured to provide its preference on time offset for LP-WUS monitoring of the cell group for power saving; or
2> if the current lpwus-OffsetPreference information for the cell group is different from the one indicated in the last transmission of the UEAssistanceInformation message including lpwus-OffsetPreference for the cell group and timer T346p associated with the cell group is not running:
3> start the timer T346p for the cell group with the timer value set to the lpwus-OffsetPreferenceProhibitTimer of the cell group;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the current lpwus-OffsetPreference.
1> if configured with configurations subject to the applicability determination procedure (i.e. CSI report configurations including csi-InferencePrediction or, if disableApplicabilityCSI-ReportConfig in applicabilityReportConfig is not configured, including configurationForBM-PredictionAndDataCollection with reportQuantity-r19 set to p-CRI or p-SSB-Index or p-CRI-RSRP or p-SSB-Index-RSRP, or ApplicabilitySetConfigCSI configurations):
2> if the applicability status of configurations subject to the applicability determination procedure has changed since the last transmission of a message containing applicabilityReportList (in RRCReconfigurationComplete or in UEAssistanceInformation or in RRCResumeComplete):
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to report assistance information about the applicability of configurations subject to the applicability determination procedure;
1> if configured to provide its preference to be configured with radio measurement resources or stop being configured with radio resources for UE-side data collection:
2> if the UE has a preference to be configured with radio measurement resources to perform UE-side data collection or to stop configured data collection configurations and did not transmit a UEAssistanceInformation message with dataCollectionPreference since it was configured to provide its preference to be configured with radio measurement resources to perform UE-side data collection; or
2> if the preference to be configured with radio measurement resources to perform UE-side data collection or to stop configured data collection configurations has changed since the last transmission of the UEAssistanceInformation message including dataCollectionPreference:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to report the UE preference to be configured with radio measurement resources for UE-side data collection;
1> if configured to provide assistance information related to logging of measurements for network-side data collection based on loggedDataCollectionAssistanceConfig:
2> if the memory reserved for the logging of radio measurements for network-side data collection has become full; or
2> if the UE determines that it has entered a low power state; or
2> if loggedDataCollectionMemoryThreshold is included in loggedDataCollectionAssistanceConfig and the amount of logged data related to radio measurements for network-side data collection has become equal to or above the loggedDataCollectionMemoryThreshold:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide assistance information related to logging of measurements for network-side data collection.
NOTE 6: It is up to UE implementation how to determine a low power state and how to determine whether the memory threshold is reached or if the memory is full.
1> if configured to provide closest reference location information for assisted SMTC and measurement gap configuration in RRC_CONNECTED state:
2> if the UE did not transmit a UEAssistanceInformation, RRCReconfigurationComplete or RRCResumeComplete message including assisted-SSB-MTC-MG-Report since it was configured to provide closest reference location information for assisted SMTC and measurement gap configuration; or
2> if the current closest reference locations are different from the ones indicated in the last transmission including assisted-SSB-MTC-MG-Report:
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide closest reference location information for assisted SMTC and measurement gap configuration;
1> if configured to provide its preference on L3 fast beam sweeping operation and timer T346q is not running:
2> if the UE has a preference for not operating on L3 fast beam sweeping and did not transmit a UEAssistanceInformation message with fbs-Preference since it was configured to provide its preference on L3 fast beam sweeping operation; or
2> if the UE has a different preference on L3 fast beam sweeping operation from the last indicated fbs-Preference:
3> start timer T346q with the timer value set to fbs-PreferenceReportingConfigProhibitTimer;
3> initiate transmission of the UEAssistanceInformation message in accordance with 5.7.4.3 to provide the UE preference for L3 fast beam sweeping operation;

