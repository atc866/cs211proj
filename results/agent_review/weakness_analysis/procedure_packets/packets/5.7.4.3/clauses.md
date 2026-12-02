# TS 38.331 v19.3.0 — 5.7.4.3 Actions related to transmission of UEAssistanceInformation message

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

## 5.7.4.3 Actions related to transmission of UEAssistanceInformation message

The UE shall set the contents of the UEAssistanceInformation message as follows:
1> if transmission of the UEAssistanceInformation message is initiated to provide a delay budget report according to 5.7.4.2 or 5.3.5.3;
2> set delayBudgetReport to type1 according to a desired value;
1> if transmission of the UEAssistanceInformation message is initiated to provide overheating assistance information according to 5.7.4.2 or 5.3.5.3;
2> if the UE experiences internal overheating:
3> if the UE prefers to temporarily reduce the number of maximum secondary component carriers:
4> include reducedMaxCCs in the OverheatingAssistance IE;
4> set reducedCCsDL to the number of maximum SCells the UE prefers to be temporarily configured in downlink;
4> set reducedCCsUL to the number of maximum SCells the UE prefers to be temporarily configured in uplink;
3> if the UE prefers to temporarily reduce maximum aggregated bandwidth of FR1:
4> include reducedMaxBW-FR1 in the OverheatingAssistance IE;
4> set reducedBW-DL to the maximum aggregated bandwidth the UE prefers to be temporarily configured across all downlink carriers of FR1;
4> set reducedBW-UL to the maximum aggregated bandwidth the UE prefers to be temporarily configured across all uplink carriers of FR1;
3> if the UE prefers to temporarily reduce maximum aggregated bandwidth of FR2-1:
4> include reducedMaxBW-FR2 in the OverheatingAssistance IE;
4> set reducedBW-DL to the maximum aggregated bandwidth the UE prefers to be temporarily configured across all downlink carriers of FR2-1;
4> set reducedBW-UL to the maximum aggregated bandwidth the UE prefers to be temporarily configured across all uplink carriers of FR2-1;
3> if the UE prefers to temporarily reduce maximum aggregated bandwidth of FR2-2:
4> include reducedMaxBW-FR2-2 in the OverheatingAssistance IE;
4> set reducedBW-FR2-2-DL to the maximum aggregated bandwidth the UE prefers to be temporarily configured across all downlink carriers of FR2-2;
4> set reducedBW-FR2-2-UL to the maximum aggregated bandwidth the UE prefers to be temporarily configured across all uplink carriers of FR2-2;
3> if the UE prefers to temporarily reduce the number of maximum MIMO layers of each serving cell operating on FR1:
4> include reducedMaxMIMO-LayersFR1 in the OverheatingAssistance IE;
4> set reducedMIMO-LayersFR1-DL to the number of maximum MIMO layers of each serving cell operating on FR1 the UE prefers to be temporarily configured in downlink;
4> set reducedMIMO-LayersFR1-UL to the number of maximum MIMO layers of each serving cell operating on FR1 the UE prefers to be temporarily configured in uplink;
3> if the UE prefers to temporarily reduce the number of maximum MIMO layers of each serving cell operating on FR2-1:
4> include reducedMaxMIMO-LayersFR2 in the OverheatingAssistance IE;
4> set reducedMIMO-LayersFR2-DL to the number of maximum MIMO layers of each serving cell operating on FR2-1 the UE prefers to be temporarily configured in downlink;
4> set reducedMIMO-LayersFR2-UL to the number of maximum MIMO layers of each serving cell operating on FR2-1 the UE prefers to be temporarily configured in uplink;
3> if the UE prefers to temporarily reduce the number of maximum MIMO layers of each serving cell operating on FR2-2:
4> include reducedMaxMIMO-LayersFR2-2 in the OverheatingAssistance IE;
4> set reducedMIMO-LayersFR2-2-DL to the number of maximum MIMO layers of each serving cell operating on FR2 the UE prefers to be temporarily configured in downlink;
4> set reducedMIMO-LayersFR2-2-UL to the number of maximum MIMO layers of each serving cell operating on FR2 the UE prefers to be temporarily configured in uplink;
2> else (if the UE no longer experiences an overheating condition):
3> do not include reducedMaxCCs, reducedMaxBW-FR1, reducedMaxBW-FR2, reducedMaxBW-FR2-2, reducedMaxMIMO-LayersFR1, reducedMaxMIMO-LayersFR2 or reducedMaxMIMO-LayersFR2-2 in OverheatingAssistance IE;
1> if transmission of the UEAssistanceInformation message is initiated to provide IDC FDM assistance information according to 5.7.4.2 or 5.3.5.3:
2> if there is at least one carrier frequency included in candidateServingFreqListNR, the UE is experiencing IDC problems that it cannot solve by itself:
3> include the field affectedCarrierFreqList with an entry for each affected carrier frequency included in candidateServingFreqListNR;
3> for each carrier frequency included in the field affectedCarrierFreqList, include interferenceDirection and set it accordingly;
2> if there is at least one supported UL CA or NR-DC combination comprising of carrier frequencies included in candidateServingFreqListNR, the UE is experiencing IDC problems that it cannot solve by itself:
3> include victimSystemType for each UL CA or NR-DC combination included in affectedCarrierFreqCombList;
3> if the UE sets victimSystemType to wlan or bluetooth:
4> include affectedCarrierFreqCombList with an entry for each supported UL CA combination comprising of carrier frequencies included in candidateServingFreqListNR, that is affected by IDC problems;
3> else:
4> optionally include affectedCarrierFreqCombList with an entry for each supported UL CA or NR-DC combination comprising of carrier frequencies included in candidateServingFreqListNR, that is affected by IDC problems;
1> if transmission of the UEAssistanceInformation message is initiated to provide IDC enhanced FDM assistance information according to 5.7.4.2 or 5.3.5.3:
2> if there is at least one affected frequency range overlapping with one candidate frequency range included in candidateServingFreqRangeListNR, and the center frequency of the affected frequency range is within the candidate frequency range included in candidateServingFreqRangeListNR, the UE is experiencing IDC problems that it cannot solve by itself:
3> include the field affectedCarrierFreqRangeList with an entry for each affected frequency range;
3> for each affected frequency range included in the field affectedCarrierFreqRangeList, include centerFreq and affectedBandwidth;
3> for each affected frequency range included in the field affectedCarrierFreqRangeList, include interferenceDirection and optionally victimSystemType, and set it accordingly;
2> if there is at least one supported UL CA or NR-DC combinations comprising of candidate frequency ranges included in candidateServingFreqRangeListNR, and each affected frequency range in the UL CA or NR-DC combination overlapping with one candidate frequency range included in candidateServingFreqRangeListNR, and the center frequency of the affected frequency range is within the candidate frequency range included in candidateServingFreqRangeListNR, the UE is experiencing IDC problems that it cannot solve by itself:
3> include the field affectedCarrierFreqRangeCombList with an entry for each supported UL CA or NR-DC combination comprising of frequency ranges that is affected by IDC problems;
3> for each affected frequency range included in the field affectedCarrierFreqRangeCombList, include centerFreq and affectedBandwidth;
3> for each UL CA or NR-DC combination included in the field affectedCarrierFreqRangeCombList, include interferenceDirection and optionally victimSystemType, and set it accordingly;
1> if transmission of the UEAssistanceInformation message is initiated to provide IDC TDM assistance information according to 5.7.4.2 or 5.3.5.3:
2> if there is at least one candidate carrier frequency included in candidateServingFreqListNR or candidate frequency range included in candidateServingFreqRangeListNR or one supported UL CA or NR-DC combination comprising of candidate carrier frequencies included in candidateServingFreqListNR or candidate frequency ranges included in candidateServingFreqRangeListNR, the UE is experiencing IDC problems that it cannot solve by itself, and affectedCarrierFreqList or affectedCarrierFreqCombList or affectedCarrierFreqRangeList or affectedCarrierFreqRangeCombList is included, and idc-TDM-AssistanceConfig is set to setup:
3> include Time Domain Multiplexing (TDM) based assistance information as indicated by idc-TDM-Assistance that could be used to resolve the IDC problems;
NOTE 1: When sending an UEAssistanceInformation message to inform the IDC problems, the UE includes all IDC assistance information in the idc-Assistance (IDC FDM assistance information) or idc-FDM-Assistance (IDC enhanced FDM assistance information) or idc-TDM-Assistance (IDC TDM assistance information) fields respectively (rather than providing e.g. the changed part(s) of the IDC assistance information in respective fields).
NOTE 2: Upon not anymore experiencing a particular IDC problem that the UE previously reported, the UE provides an IDC indication with the modified contents of the UEAssistanceInformation message (e.g. by not including the IDC assistance information in the idc-Assistance or idc-FDM-Assistance or idc-TDM-Assistance fields).
1> if transmission of the UEAssistanceInformation message is initiated to provide drx-Preference of a cell group for power saving or for DTX/DRX configuration preference according to 5.7.4.2 or 5.3.5.3:
2> include drx-Preference in the UEAssistanceInformation message;
2> if the UE has a preference on DRX parameters for the cell group or cell DTX/DRX related parameters:
3> if the UE has a preference for the long DRX cycle or for cellDTX-DRX-Cycle:
4> include preferredDRX-LongCycle in the DRX-Preference IE and set it to the preferred value;
3> if the UE has a preference for the DRX inactivity timer:
4> include preferredDRX-InactivityTimer in the DRX-Preference IE and set it to the preferred value;
3> if the UE has a preference for the short DRX cycle:
4> include preferredDRX-ShortCycle in the DRX-Preference IE and set it to the preferred value;
3> if the UE has a preference for the short DRX timer:
4> include preferredDRX-ShortCycleTimer in the DRX-Preference IE and set it to the preferred value;
2> else (if the UE has no preference on DRX parameters for the cell group):
3> do not include preferredDRX-LongCycle, preferredDRX-InactivityTimer, preferredDRX-ShortCycle and preferredDRX-ShortCycleTimer in the DRX-Preference IE;
NOTE 2a: If drx-Preference contains only preferredDRX-LongCycle and it is shorter than the configured cellDTX-DRX-Cycle it implies preference for cell DTX/DRX.
1> if transmission of the UEAssistanceInformation message is initiated to provide maxBW-Preference of a cell group for power saving according to 5.7.4.2 or 5.3.5.3:
2> include maxBW-Preference in the UEAssistanceInformation message;
2> if the UE has a preference on the maximum aggregated bandwidth for the cell group:
3> if the UE prefers to reduce the maximum aggregated bandwidth of FR1:
4> include reducedMaxBW-FR1 in the MaxBW-Preference IE;
4> set reducedBW-DL to the maximum aggregated bandwidth the UE desires to have configured across all downlink carriers of FR1 in the cell group;
4> set reducedBW-UL to the maximum aggregated bandwidth the UE desires to have configured across all uplink carriers of FR1 in the cell group;
3> if the UE prefers to reduce the maximum aggregated bandwidth of FR2-1:
4> include reducedMaxBW-FR2 in the MaxBW-Preference IE;
4> set reducedBW-DL to the maximum aggregated bandwidth the UE desires to have configured across all downlink carriers of FR2-1 in the cell group;
4> set reducedBW-UL to the maximum aggregated bandwidth the UE desires to have configured across all uplink carriers of FR2-1 in the cell group;
2> else (if the UE has no preference on the maximum aggregated bandwidth for the cell group):
3> do not include reducedMaxBW-FR1 and reducedMaxBW-FR2 in the MaxBW-Preference IE;
1> if transmission of the UEAssistanceInformation message is initiated to provide maxBW-PreferenceFR2-2 of a cell group for power saving according to 5.7.4.2 or 5.3.5.3:
2> include maxBW-PreferenceFR2-2 in the UEAssistanceInformation message;
3> if the UE prefers to reduce the maximum aggregated bandwidth of FR2-2:
4> include reducedMaxBW-FR2-2 in the MaxBW-PreferenceFR2-2 IE;
4> set reducedBW-FR2-2-DL to the maximum aggregated bandwidth the UE desires to have configured across all downlink carriers of FR2-2 in the cell group;
4> set reducedBW-FR2-2-UL to the maximum aggregated bandwidth the UE desires to have configured across all uplink carriers of FR2-2 in the cell group;
2> else (if the UE has no preference on the maximum aggregated bandwidth for the cell group):
3> do not include reducedMaxBW-FR2-2 in the MaxBW-PreferenceFR2-2 IE;
1> if transmission of the UEAssistanceInformation message is initiated to provide maxCC-Preference of a cell group for power saving according to 5.7.4.2 or 5.3.5.3:
2> include maxCC-Preference in the UEAssistanceInformation message;
2> if the UE has a preference on the maximum number of secondary component carriers for the cell group:
3> include reducedMaxCCs in the MaxCC-Preference IE;
3> set reducedCCsDL to the number of maximum SCells the UE desires to have configured in downlink in the cell group;
3> set reducedCCsUL to the number of maximum SCells the UE desires to have configured in uplink in the cell group;
2> else (if the UE has no preference on the maximum number of secondary component carriers for the cell group):
3> do not include reducedMaxCCs in the MaxCC-Preference IE;
NOTE 3: The UE can implicitly indicate a preference for NR SCG release by reporting the maximum aggregated bandwidth preference for power saving of the cell group, if configured, as zero for both FR1 and FR2, and by reporting the maximum number of secondary component carriers for power saving of the cell group, if configured, as zero for both uplink and downlink.
1> if transmission of the UEAssistanceInformation message is initiated to provide maxMIMO-LayerPreference of a cell group for power saving according to 5.7.4.2 or 5.3.5.3:
2> include maxMIMO-LayerPreference in the UEAssistanceInformation message;
2> if the UE has a preference on the maximum number of MIMO layers for the cell group:
3> if the UE prefers to reduce the number of maximum MIMO layers of each serving cell operating on FR1:
4> include reducedMaxMIMO-LayersFR1 in the MaxMIMO-LayerPreference IE;
4> set reducedMIMO-LayersFR1-DL to the preferred maximum number of downlink MIMO layers of each BWP of each FR1 serving cell that the UE operates on in the cell group;
4> set reducedMIMO-LayersFR1-UL to the preferred maximum number of uplink MIMO layers of each FR1 serving cell that the UE operates on in the cell group;
3> if the UE prefers to reduce the number of maximum MIMO layers of each serving cell operating on FR2-1:
4> include reducedMaxMIMO-LayersFR2 in the MaxMIMO-LayerPreference IE;
4> set reducedMIMO-LayersFR2-DL to the preferred maximum number of downlink MIMO layers of each BWP of each FR2-1 serving cell that the UE operates on in the cell group;
4> set reducedMIMO-LayersFR2-UL to the preferred maximum number of uplink MIMO layers of each FR2-1 serving cell that the UE operates on in the cell group;
2> else (if the UE has no preference on the maximum number of MIMO layers for the cell group):
3> do not include reducedMaxMIMO-LayersFR1 and reducedMaxMIMO-LayersFR2 in the MaxMIMO-LayerPreference IE;
1> if transmission of the UEAssistanceInformation message is initiated to provide maxMIMO-LayerPreferenceFR2-2 of a cell group for power saving according to 5.7.4.2 or 5.3.5.3:
2> include maxMIMO-LayerPreferenceFR2-2 in the UEAssistanceInformation message;
2> if the UE has a preference on the maximum number of MIMO layers for the cell group for FR2-2:
3> if the UE prefers to reduce the number of maximum MIMO layers of each serving cell operating on FR2-2:
4> include reducedMaxMIMO-LayersFR2-2 in the MaxMIMO-LayerPreferenceFR2-2 IE;
4> set reducedMIMO-LayersFR2-2-DL to the preferred maximum number of downlink MIMO layers of each BWP of each FR2-2 serving cell that the UE operates on in the cell group;
4> set reducedMIMO-LayersFR2-2-UL to the preferred maximum number of uplink MIMO layers of each FR2-2 serving cell that the UE operates on in the cell group;
2> else (if the UE has no preference on the maximum number of MIMO layers for the cell group):
3> do not include reducedMaxMIMO-LayersFR2-2 in the MaxMIMO-LayerPreferenceFR2-2 IE;
1> if transmission of the UEAssistanceInformation message is initiated to provide minSchedulingOffsetPreference of a cell group for power saving according to 5.7.4.2 or 5.3.5.3:
2> include minSchedulingOffsetPreference in the UEAssistanceInformation message;
2> if the UE has a preference on the minimum scheduling offset for cross-slot scheduling for the cell group:
3> if the UE has a preference for the value of K0 (TS 38.214 [19], clause 5.1.2.1) for cross-slot scheduling with 15 kHz SCS:
4> include preferredK0-SCS-15kHz in the MinSchedulingOffsetPreference IE and set it to the desired value of K0;
3> if the UE has a preference for the value of K0 for cross-slot scheduling with 30 kHz SCS:
4> include preferredK0-SCS-30kHz in the MinSchedulingOffsetPreference IE and set it to the desired value of K0;
3> if the UE has a preference for the value of K0 for cross-slot scheduling with 60 kHz SCS:
4> include preferredK0-SCS-60kHz in the MinSchedulingOffsetPreference IE and set it to the desired value of K0;
3> if the UE has a preference for the value of K0 for cross-slot scheduling with 120 kHz SCS:
4> include preferredK0-SCS-120kHz in the MinSchedulingOffsetPreference IE and set it to the desired value of K0;
3> if the UE has a preference for the value of K2 (TS 38.214 [19], clause 6.1.2.1) for cross-slot scheduling with 15 kHz SCS:
4> include preferredK2-SCS-15kHz in the MinSchedulingOffsetPreference IE and set it to the desired value of K2;
3> if the UE has a preference for the value of K2 for cross-slot scheduling with 30 kHz SCS:
4> include preferredK2-SCS-30kHz in the MinSchedulingOffsetPreference IE and set it to the desired value of K2;
3> if the UE has a preference for the value of K2 for cross-slot scheduling with 60 kHz SCS:
4> include preferredK2-SCS-60kHz in the MinSchedulingOffsetPreference IE and set it to the desired value of K2;
3> if the UE has a preference for the value of K2 for cross-slot scheduling with 120 kHz SCS:
4> include preferredK2-SCS-120kHz in the MinSchedulingOffsetPreference IE and set it to the desired value of K2;
2> else (if the UE has no preference on the minimum scheduling offset for cross-slot scheduling for the cell group):
3> do not include preferredK0 and preferredK2 in the MinSchedulingOffsetPreference IE;
1> if transmission of the UEAssistanceInformation message is initiated to provide minSchedulingOffsetPreferenceExt of a cell group for power saving according to 5.7.4.2 or 5.3.5.3:
2> include minSchedulingOffsetPreferenceExt in the UEAssistanceInformation message;
2> if the UE has a preference on the minimum scheduling offset for cross-slot scheduling for the cell group for FR2-2:
3> include minSchedulingOffsetPreferenceExt in the UEAssistanceInformation message;
4> if the UE has a preference for the value of K0 (TS 38.214 [19], clause 5.1.2.1) for cross-slot scheduling with 480 kHz SCS:
5> include preferredK0-SCS-480kHz in the minSchedulingOffsetPreferenceExt IE and set it to the desired value of K0;
4> if the UE has a preference for the value of K0 for cross-slot scheduling with 960 kHz SCS:
5> include preferredK0-SCS-960kHz in the minSchedulingOffsetPreferenceExt IE and set it to the desired value of K0;
4> if the UE has a preference for the value of K2 for cross-slot scheduling with 480 kHz SCS:
5> include preferredK2-SCS-480kHz in the minSchedulingOffsetPreferenceExt IE and set it to the desired value of K2;
4> if the UE has a preference for the value of K2 for cross-slot scheduling with 960 kHz SCS:
5> include preferredK2-SCS-960kHz in the minSchedulingOffsetPreferenceExt IE and set it to the desired value of K2;
3> else (if the UE has no preference on the minimum scheduling offset for cross-slot scheduling for the cell group):
4> do not include preferredK0 and preferredK2 in the minSchedulingOffsetPreferenceExt IE;
1> if transmission of the UEAssistanceInformation message is initiated to provide a release preference according to 5.7.4.2 or 5.3.5.3:
2> include releasePreference in the UEAssistanceInformation message;
2> set preferredRRC-State to the desired RRC state on transmission of the UEAssistanceInformation message;
1> if transmission of the UEAssistanceInformation message is initiated to provide an indication of preference in being provisioned with reference time information according to 5.7.4.2 or 5.3.5.3:
2> if the UE has a preference in being provisioned with reference time information:
3> set referenceTimeInfoPreference to true;
2> else:
3> set referenceTimeInfoPreference to false.
1> if transmission of the UEAssistanceInformation message is initiated to provide preference on FR2 UL gap according to 5.7.4.2 or 5.3.5.3:
2> if the UE has a preference for FR2 UL gap configuration:
3> set ul-GapFR2-PatternPreference to the preferred FR2 UL gap pattern;
2> else (if the UE has no preference for the FR2 UL gap configuration):
3> do not include ul-GapFR2-PatternPreference in the UL-GapFR2-Preference IE.
1> if transmission of the UEAssistanceInformation message is initiated to provide musim-GapPreferenceList and/or musim-GapPriorityPreferenceList and/or musim-GapKeepPreference, or provide MUSIM assistance information for leaving RRC_CONNECTED according to 5.7.4.2 or 5.3.5.3:
2> if the UE has a preference for MUSIM periodic gap(s):
3> include musim-GapPreferenceList with an entry for each periodic gap the UE prefers to be configured;
4> set musim-GapLength and musim-GapRepetitionAndOffset in the musim-GapInfo IE to the values of the length and the repetition/offset of the gap(s), respectively, the UE prefers to be configured with;
4> if UE has a preference for MUSIM gap priority;
5> include the musim-GapPriorityPreferenceList the UE prefers to be configured;
2> if the UE has a preference for MUSIM aperiodic gap:
3> include the field musim-GapPreferenceList, with one entry for the aperiodic gap the UE prefers to be configured;
4> include musim-GapLength in the musim-GapInfo IE and set it to the values of the length of the gap the UE prefers to be configured with;
4> optionally include musim-Starting-SFN-AndSubframe in the musim-GapInfo IE and set it to the starting SFN/subframe of the gap the UE prefers to be configured with;
2> if the UE has a preference to keep all colliding MUSIM gaps:
3> include the musim-GapKeepPreference;
2> if the UE has no longer preference for the periodic/aperiodic gaps:
3> do not include musim-GapPreferenceList, musim-GapPriorityPreferenceList and musim-GapKeepPreference in the musim-Assistance IE;
2> if UE has a preference to leave RRC_CONNECTED state:
3> set musim-PreferredRRC-State to the preferred RRC state.
1> if transmission of the UEAssistanceInformation message is initiated to provide musim-CapRestriction according to 5.7.4.2 or 5.3.5.3:
2> if UE has a preference for temporary capability restriction:
3> if UE has a preference for serving cell(s), except PCell, and/or SCG to be released:
4> include the musim-Cell-SCG-ToRelease;
5> set musim-CellToRelease to include the serving cell(s) the UE prefers to be released;
5> set scg-ReleasePreference to scgReleasePreferred if the UE prefers the SCG to be released;
3> if UE has a preference to indicate the serving cells with restricted capabilities:
4> include the musim-CellToAffectList the UE prefers to be configured;
5> include the musim-ServCellIndex and the musim-MIMO-Layers-DL/ musim-MIMO-Layers-UL/ musim-SupportedBandwidth-DL/ musim-SupportedBandwidth-UL for the corresponding serving cell;
3> if UE has a preference to indicate the maximum number of CCs:
4> include the musim-CapRestriction for the musim-MaxCC the UE prefers to be configured;
5> include the musim-MaxCC-TotalDL/ musim-MaxCC-TotalUL/ musim-MaxCC-FR1-DL/ musim-MaxCC-FR1-UL/ musim-MaxCC-FR2-1-DL/ musim-MaxCC-FR2-2-UL/ musim-MaxCC-FR2-2-DL/ musim-MaxCC-FR2-2-UL for the corresponding maximum number of CCs;
3> if UE has a preference to indicate band(s) and/or combination(s) of bands with capabilities restricted which comprise of the band(s) that is/are indicated in musim-CandidateBandList:
4> include the musim-AffectededBandsList the UE prefer to be configured with capabilities restricted;
5> include the musim-bandEntryIndex for each band or each band of the combination(s) for which capabilities are restricted;
5> include the musim-CapabilityRestricted for the corresponding band;
3> if UE has a preference to indicate band(s) and/or combination(s) of bands to be avoided which comprise of band(s) that is indicated in musim-CandidateBandList:
4> include the musim-AvoidedBandsList the UE prefers not to be configured;
5> include the musim-bandEntryIndex for each band or each band of the combination(s) to be avoided;
2> if UE has no longer preference for temporary capability restriction indicated by musim-Cell-SCG-ToRelease, musim-CellToAffectList, musim-MaxCC, musim-AffectededBandsList and/or musim-AvoidedBandsList:
3> do not include the corresponding temporary capability restriction preference in the musim-CapRestriction;
1> if transmission of the UEAssistanceInformation message is initiated to provide musim-NeedForGapsInfoNR according to 5.7.4.2 or 5.3.5.3:
2> include intraFreq-needForGap and set the gap requirement information of intra-frequency measurement for each supported NR serving cell;
2> if the requestedTargetBandFilterNR-r16 of NeedForGapsConfigNR is configured:
3> for each supported NR band included in requestedTargetBandFilterNR-r16, include an entry in interFreq-needForGap and set the measurement gap requirement information for that band;
2> else:
3> include an entry in interFreq-needForGap and set the measurement gap requirement information for each supported NR band;
1> if transmission of the UEAssistanceInformation message is initiated to provide the relaxation state of RLM measurements of a cell group according to 5.7.4.2:
2> if the UE performs RLM measurement relaxation on the cell group according to TS 38.133 [14]:
3> set the rlm-MeasRelaxationState to true;
2> else:
3> set the rlm-MeasRelaxationState to false;
1> if transmission of the UEAssistanceInformation message is initiated to provide the relaxation state of BFD measurements of a cell group:
2> for each serving cell of the cell group:
3> if the UE performs BFD measurement relaxation on this serving cell according to TS 38.133 [14]:
4> set the n-th bit of bfd-MeasRelaxationState to '1', where n is equal to the servCellIndex value + 1 of the serving cell;
3> else:
4> set the n-th bit of bfd-MeasRelaxationState to '0', where n is equal to the servCellIndex value + 1 of the serving cell.
1> if transmission of the UEAssistanceInformation message is initiated to indicate availability of data mapped to radio bearers not configured for SDT according to 5.7.4.2:
2> include the nonSDT-DataIndication in the UEAssistanceInformation message;
2> include and set the resumeCause according to the information received from the upper layers, if provided.
1> if transmission of the UEAssistanceInformation message is initiated to provide an indication of preference for SCG deactivation according to 5.7.4.2:
2> include scg-DeactivationPreference in the UEAssistanceInformation message;
2> set the scg-DeactivationPreference to scg-DeactivationPreferred if the UE prefers the SCG to be deactivated, otherwise set it to noPreference;
1> if transmission of the UEAssistanceInformation message is initiated to provide an indication that the UE has uplink data related to a deactivated SCG according to 5.7.4.2:
2> include uplinkData in the UEAssistanceInformation message.
1> if transmission of the UEAssistanceInformation message is initiated to provide an indication about whether the criterion for RRM relaxation for connected mode is fulfilled or not fulfilled:
2> if the criterion for RRM measurement relaxation for connected mode is fulfilled:
3> set the rrm-MeasRelaxationFulfilment to true;
2> else:
3> set the rrm-MeasRelaxationFulfilment to false.
1> if transmission of the UEAssistanceInformation message is initiated to provide the service link propagation delay difference between serving cell and neighbour cell(s) according to 5.7.4.2;
2> include the propagationDelayDifference for each neighbour cell in the neighCellInfoList;
1> if transmission of the UEAssistanceInformation message is initiated to provide preference on multi-Rx operation for FR2 according to 5.7.4.2:
2> if the UE has a preference for not operating on multi-Rx (i.e. not supporting simultaneous reception with different QCL-typeD) for FR2:
3> set multiRx-PreferenceFR2 to single;
2> else (if the UE has the preference for operating on multi-Rx for FR2):
3> set multiRx-PreferenceFR2 to multiple.
1> if transmission of the UEAssistanceInformation message is initiated to indicate the availability of flight path information according to 5.7.4.2 or 5.3.5.3;
2> include the flightPathInfoAvailable;
1> if transmission of the UEAssistanceInformation message is initiated to provide UL traffic information according to 5.7.4.2 or 5.3.5.3:
2> for each PDU session for which the UE intends to provide UL traffic information in this UEAssistanceInformation message:
3> set pdu-SessionID to the value of the concerned PDU session ID;
3> if transmission of the UEAssistanceInformation message is initiated to provide UL traffic information according to 5.3.5.3:
4> stop timer T346l for each QoS flow of this PDU session for which the UE intends to provide UL traffic information in this UEAssistanceInformation message;
3> for each QoS flow of this PDU session for which timer T346l is not running and for which the UE intends to provide UL traffic information in this UEAssistanceInformation message:
4> start timer T346l associated to this QoS flow with the timer value set to the value of ul-TrafficInfoProhibitTimer;
4> set qfi to the value of the concerned QFI;
4> if the jitter range measurement is available; and
4> if the UE did not provide jitter range since it was configured to provide UL traffic information, or if the measured jitter range has changed since the last transmission of the UEAssistanceInformation message containing jitterRange:
5> set jitterRange to the latest measured value of the jitter range;
4> if the burst arrival time measurement is available; and
4> if the UE did not provide burst arrival time since it was configured to provide UL traffic information, or if the measured burst arrival time has changed since the last transmission of the UEAssistanceInformation message containing burstArrivalTime:
5> set burstArrivalTime to the latest measured value of the burst arrival time;
4> if the traffic periodicity measurement is available; and
4> if the UE did not provide traffic periodicity since it was configured to provide UL traffic information, or if the measured traffic periodicity has changed since the last transmission of the UEAssistanceInformation message containing trafficPeriodicity:
5> set trafficPeriodicity to the latest measured value of the traffic periodicity;
4> if the UE did not provide pdu-SetIdentification since it was configured to provide UL traffic information, or if the information previously provided in pdu-SetIdentification has changed since the last transmission of the UEAssistanceInformation message containing pdu-SetIdentification:
5> if the UE is able to identify PDU Set(s) for the QoS flow:
6> set pdu-SetIdentification to true;
5> else:
6> set pdu-SetIdentification to false.
4> if the UE did not provide psi-Identification since it was configured to provide UL traffic information, or if the information previously provided in psi-Identification has changed since the last transmission of the UEAssistanceInformation message containing psi-Identification:
5> if the UE is able to identify PSI(s) for the QoS flow:
6> set psi-Identification to true;
5> else:
6> set psi-Identification to false.
1> if transmission of the UEAssistanceInformation message is initiated to report relay UE information with non-3GPP connection(s) according to 5.7.4.2:
2> include n3c-relayUE-InfoList in the UEAssistanceInformation message;
1> if transmission of the UEAssistanceInformation message is initiated to report the UE's preference for gap occasion cancellation ratio according to 5.7.4.2:
2> if gapUE is configured under measGapConfig; and
2> if the UE has the preference for gap occasion cancellation ratio for per UE gap:
3> set perUE to the preferred gap occasion cancellation ratio;
2> if gapFR1 or gapFR2 is configured under measGapConfig:
3> if the UE has the preference for gap occasion cancellation ratio for FR1:
4> set fr1 to the preferred gap occasion cancellation ratio;
3> if the UE has the preference for gap occasion cancellation ratio for FR2:
4> set fr2 to the preferred gap occasion cancellation ratio;
2> if gapToAddModList is configured under measGapConfig:
3> include the preferred gap occasion cancellation ratio for each measurement gap configuration with measGapId for which the UE has preferred gap occasion cancellation ratio;
1> if transmission of the UEAssistanceInformation message is initiated to provide lpwus-OffsetPreference of a cell group according to 5.7.4.2 or 5.3.5.3:
2> include lpwus-OffsetPreference in the UEAssistanceInformation message;
2> if the UE has a preference on time offset for LP-WUS monitoring:
3> set the timeOffset to the preferred offset value;
2> else (if the UE has no preference on time offset for LP-WUS monitoring for the cell group):
3> do not include timeOffset in the lpwus-OffsetPreference IE;
1> if transmission of the UEAssistanceInformation message is initiated to report assistance information about the applicability of configurations subject to applicability determination procedure according to 5.7.4.2:
2> include applicabilityReportList in this UEAssistanceInformation message;
2> for each serving cell:
3> if the cell is configured with at least one reportConfigId associated to a CSI-ReportConfig including csi-InferencePrediction, or, if disableApplicabilityCSI-ReportConfig in applicabilityReportConfig is not configured, including configurationForBM-PredictionAndDataCollection with reportQuantity-r19 set to p-CRI or p-SSB-Index or p-CRI-RSRP or p-SSB-Index-RSRP, for which the applicability status has changed; or
3> if the associated serving cell index is included within any ApplicabilityConfig stored at the UE and the applicability status for at least one of the associated ApplicabilitySetConfigCSI has changed:
4> include an entry in applicabilityReportList in the UEAssistanceInformation message, and set the content as follows:
5> set the applicabilityCellId to the serving cell index of the cell;
5> for each configured reportConfigId associated to a CSI-ReportConfig including csi-InferencePrediction, or, if disableApplicabilityCSI-ReportConfig in applicabilityReportConfig is not configured, including configurationForBM-PredictionAndDataCollection with reportQuantity-r19 set to p-CRI or p-SSB-Index or p-CRI-RSRP or p-SSB-Index-RSRP, for which the applicability status has changed:
6> include an entry in the applicabilityInfoReportList and set the content as follows:
7> set the csi-ReportConfigId within applicabilityInfoReportId to the corresponding reportConfigId;
7> set the applicabilityStatus to the applicability status of the configuration corresponding to the applicabilityInfoReportId;
7> if the applicabilityStatus is set to inapplicable:
8> if the UE prefers to release the concerned CSI-ReportConfig, include releaseConfigurationPreference;
5> for each ApplicabilitySetConfigCSI configuration stored at the UE, associated with the concerned serving cell and for which the applicability status has changed:
6> include an entry in the applicabilityInfoReportList and set the content as follows:
7> set the applicabilitySetId within applicabilityInfoReportId to the corresponding applicabilitySetConfigId;
7> set the applicabilityStatus to the applicability status of the configuration corresponding to the applicabilityInfoReportId;
7> if the applicabilityStatus is set to inapplicable:
8> if the UE prefers to release the concerned configuration, include releaseConfigurationPreference;
1> if transmission of the UEAssistanceInformation message is initiated to report the UE preference to be configured or stop being configured with radio resources to perform UE-side data collection according to 5.7.4.2:
2> include dataCollectionPreference in this UEAssistanceInformation message;
2> if the UE prefers to be configured with radio resources to perform data collection:
3> if the UE is configured with dataCollectionPreferenceConfig, but has no stored candidate configurations for UE-side data collection:
4> set dataCollectionRequest to true;
3> else if the UE is configured with dataCollectionPreferenceConfig including, for at least one serving cell, at least one candidate configuration for UE-side data collection:
4> for each serving cell configured with candidate UE-side data collection configuration(s) and for which the UE has one or more preferred radio resource configuration(s):
5> include an entry in dataCollectionPreferredConfigurationList and set the content as follows:
6> set the dataCollectionServCellIndex to the serving cell index of the cell;
6> include in dataCollectionCandidateIdList the dataCollectionCandidateConfigId associated with each preferred candidate UE-side data collection configuration;
2> if the UE no longer prefers to be configured with radio resources to perform data collection:
3> for each serving cell configured with one or more UE-side data collection configuration(s) corresponding to a CSI-ReportConfig and for which the UE prefers to stop UE-side data collection:
4> include an entry in dataCollectionStopConfigurationList and set the content as follows:
5> set the dataCollectionStopServCellIndex to the serving cell index of the cell;
5> include in dataCollectionIdList the reportConfigId associated with the CSI-ReportConfig including the UE-side data collection configuration(s) that the UE prefers to stop;
1> if transmission of the UEAssistanceInformation message is initiated to provide assistance information related to logging of measurements for network-side data collection according to 5.7.4.2:
2> if the UE determines that it has entered a low power state:
3> set lowPowerState to true;
2> if the memory reserved for the logging of radio measurements for network-side data collection has become full:
3> set memoryStatus to full;
2> else if loggedDataCollectionMemoryThreshold is configured and if the amount of logged data related to radio measurements for network-side data collection has become equal to or above the loggedDataCollectionMemoryThreshold:
3> set memoryStatus to aboveThreshold;
NOTE 3a: It is up to UE implementation how to determine the low power state or that the memory threshold is reached or the memory is full.
1> if transmission of the UEAssistanceInformation message is initiated to provide closest reference location information for assisted SMTC and measurement gap configuration in RRC_CONNECTED state according to 5.7.4.2;
2> set the assisted-SSB-MTC-MG-Report with an indication of closest reference locations to the current UE’s position determined by closestLocsToReport;
1> if transmission of the UEAssistanceInformation message is initiated to provide preference on L3 fast beam sweeping operation according to 5.7.4.2 or 5.3.5.3:
2> if the UE has a preference for not operating on L3 fast beam sweeping:
3> set fbs-Preference to notPreferred;
2> else (if the UE has the preference for operating on L3 fast beam sweeping):
3> set fbs-Preference to preferred.
The UE shall set the contents of the UEAssistanceInformation message for configured grant assistance information for NR sidelink communication or NR sidelink positioning:
1> if configured to provide configured grant assistance information for NR sidelink:
2> include the sl-UE-AssistanceInformationNR;
1> if configured to provide configured grant assistance information for NR sidelink positioning:
2> include the sl-PRS-UE-AssistanceInformationNR;
NOTE 4: It is up to UE implementation when and how to trigger configured grant assistance information for NR sidelink communication or NR sidelink positioning.
The UE shall:
1> if the procedure was triggered to provide configured grant assistance information for NR sidelink communication by an NR RRCReconfiguration message that was embedded within an E-UTRA RRCConnectionReconfiguration:
2> submit the UEAssistanceInformation to lower layers via SRB1, embedded in E-UTRA RRC message ULInformationTransferIRAT as specified in TS 36.331 [10], clause 5.6.28;
1> else if the procedure was triggered to provide UE preference for SCG deactivation or to indicate that the UE with a deactivate SCG has uplink data to send on a DRB for which there is no MCG RLC bearer:
2> submit the UEAssistanceInformation via SRB1 to lower layers for transmission;
1> else if the UE is in (NG)EN-DC:
2> if SRB3 is configured and the SCG is not deactivated:
3> submit the UEAssistanceInformation message via SRB3 to lower layers for transmission;
2> else:
3> submit the UEAssistanceInformation message via the E-UTRA MCG embedded in E-UTRA RRC message ULInformationTransferMRDC as specified in TS 36.331 [10].
1> else if the UE is in NR-DC:
2> if the UE assistance configuration that triggered this UE assistance information is associated with the SCG:
3> if SRB3 is configured and the SCG is not deactivated:
4> submit the UEAssistanceInformation message via SRB3 to lower layers for transmission;
3> else:
4> submit the UEAssistanceInformation message via the NR MCG embedded in NR RRC message ULInformationTransferMRDC as specified in 5.7.2a.3;
2> else:
3> submit the UEAssistanceInformation message via SRB1 to lower layers for transmission;
1> else:
2> submit the UEAssistanceInformation message to lower layers for transmission.

