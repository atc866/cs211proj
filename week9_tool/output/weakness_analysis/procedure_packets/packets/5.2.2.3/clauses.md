# TS 38.331 v19.3.0 — 5.2.2.3 Acquisition of System Information

## 5 Procedures



## 5.2 System information



## 5.2.2 System information acquisition



## 5.2.2.3 Acquisition of System Information



## 5.2.2.3.1 Acquisition of MIB and SIB1

The UE shall:
1> apply the specified BCCH configuration defined in 9.1.1.1;
1> if the UE is in RRC_IDLE or in RRC_INACTIVE; or
1> if the UE is in RRC_CONNECTED while T311 is running:
2> acquire the MIB, which is scheduled as specified in TS 38.213 [13];
2> if the UE is unable to acquire the MIB;
3> perform the actions as specified in clause 5.2.2.5;
2> else:
3> perform the actions specified in clause 5.2.2.4.1.
1> if the UE is in RRC_CONNECTED with an active BWP with common search space configured by searchSpaceSIB1 and pagingSearchSpace and has received an indication about change of system information; or
1> if the UE is in RRC_CONNECTED with an active BWP with common search space configured by searchSpaceSIB1 and the UE has not stored a valid version of a SIB or posSIB, in accordance with clause 5.2.2.2.1, of one or several required SIB(s) or posSIB(s) in accordance with clause 5.2.2.1, and, UE has not acquired SIB1 in current modification period; or
1> if the UE is in RRC_CONNECTED with an active BWP with common search space configured by searchSpaceSIB1, and, the UE has not stored a valid version of a SIB or posSIB, in accordance with clause 5.2.2.2.1, of one or several required SIB(s) or posSIB(s) in accordance with clause 5.2.2.1, and, si-BroadcastStatus for the required SIB(s) or posSI-BroadcastStatus for the required posSIB(s) is set to notBroadcasting in acquired SIB1 in current modification period; or
1> if the UE is in RRC_IDLE or in RRC_INACTIVE; or
1> if the UE is in RRC_CONNECTED while T311 is running:
2> if ssb-SubcarrierOffset indicates SIB1 is transmitted in the cell (TS 38.213 [13]) and if SIB1 acquisition is required for the UE:
3> acquire the SIB1, which is scheduled as specified in TS 38.213 [13];
3> if the UE is unable to acquire the SIB1:
4> perform the actions as specified in clause 5.2.2.5;
3> else:
4> upon acquiring SIB1, perform the actions specified in clause 5.2.2.4.2.
2> else if SIB1 acquisition is required for the UE and ssb-SubcarrierOffset indicates that SIB1 is not scheduled in the cell:
3> if the UE has a stored valid version of od-sib1-Config for this cell as specified in clause 5.2.2.4.28:
4> if the SIB1 acquisition is upon receiving an indication that the system information has changed or upon receiving a PWS notification:
5> acquire the SIB1 (see clause 5.2.2.2.2), which is scheduled as specified in TS 38.213 [13];
4> else:
5> if the UE is in RRC_IDLE or in RRC_INACTIVE; or
5> if the UE is in RRC_CONNECTED while T311 is running:
6> perform the actions as specified in clause 5.2.2.3.3b;
3> else:
4> perform the actions as specified in clause 5.2.2.5.
NOTE 1: The UE in RRC_CONNECTED is only required to acquire broadcasted SIB1 if the UE can acquire it without disrupting unicast or MBS multicast data reception, i.e., the broadcast and unicast/MBS multicast beams are quasi co-located. The UE in RRC_INACTIVE state while T319a is running, is only required to acquire broadcasted SIB1 and MIB if the UE can acquire them without disrupting unicast data reception, i.e. the broadcast and unicast beams are quasi co-located.
NOTE 2: UE in RRC_INACTIVE that does not support inactiveStateNTN-r17 enters RRC_IDLE upon cell reselection between TN cell and NTN cell, and initiates the NAS signalling connection recovery (see TS 24.501 [23]).
NOTE 3: It is up to UE implementation to check if SIB1 is currently being broadcasted for a cell before triggering SIB1 request procedure of that cell.

## 5.2.2.3.2 Acquisition of an SI message

For SI message acquisition PDCCH monitoring occasion(s) are determined according to searchSpaceOtherSystemInformation. If searchSpaceOtherSystemInformation is set to zero, PDCCH monitoring occasions for SI message reception in SI-window are same as PDCCH monitoring occasions for SIB1 where the mapping between PDCCH monitoring occasions and SSBs is specified in TS 38.213[13]. If searchSpaceOtherSystemInformation is not set to zero, PDCCH monitoring occasions for SI message are determined based on search space indicated by searchSpaceOtherSystemInformation. PDCCH monitoring occasions for SI message which are not overlapping with UL symbols (determined according to tdd-UL-DL-ConfigurationCommon) are sequentially numbered from one in the SI window. The [x×N+K]th PDCCH monitoring occasion (s) for SI message in SI-window corresponds to the Kth transmitted SSB, where x = 0, 1, ...X-1, K = 1, 2, …N, N is the number of actual transmitted SSBs determined according to ssb-PositionsInBurst in SIB1 and X is equal to CEIL(number of PDCCH monitoring occasions in SI-window/N). The actual transmitted SSBs are sequentially numbered from one in ascending order of their SSB indexes. The UE assumes that, in the SI window, PDCCH for an SI message is transmitted in at least one PDCCH monitoring occasion corresponding to each transmitted SSB and thus the selection of SSB for the reception SI messages is up to UE implementation.
When acquiring an SI message, the UE shall:
1> determine the start of the SI-window for the concerned SI message as follows:
2> if the concerned SI message is configured in the schedulingInfoList:
3> for the concerned SI message, determine the number n which corresponds to the order of entry in the list of SI messages configured by schedulingInfoList in si-SchedulingInfo in SIB1;
3> determine the integer value x = (n – 1) × w, where w is the si-WindowLength;
3> the SI-window starts at the slot #a, where a = x mod N, in the radio frame for which SFN mod T = FLOOR(x/N), where T is the si-Periodicity of the concerned SI message and N is the number of slots in a radio frame as specified in TS 38.211 [16];
2> else if the concerned SI message is configured in the schedulingInfoList2;
3> determine the integer value x = (si-WindowPosition -1) × w, where w is the si-WindowLength;
3> the SI-window starts at the slot #a, where a = x mod N, in the radio frame for which SFN mod T = FLOOR(x/N), where T is the si-Periodicity of the concerned SI message and N is the number of slots in a radio frame as specified in TS 38.211 [16];
2> else if the concerned SI message is configured in the posSchedulingInfoList and offsetToSI-Used is not configured:
3> create a concatenated list of SI messages by appending the posSchedulingInfoList in posSI-SchedulingInfo in SIB1 to schedulingInfoList in si-SchedulingInfo in SIB1;
3> for the concerned SI message, determine the number n which corresponds to the order of entry in the concatenated list;
3> determine the integer value x = (n – 1) × w, where w is the si-WindowLength;
3> the SI-window starts at the slot #a, where a = x mod N, in the radio frame for which SFN mod T = FLOOR(x/N), where T is the posSI-Periodicity of the concerned SI message and N is the number of slots in a radio frame as specified in TS 38.211 [16];
2> else if the concerned SI message is configured by the posSchedulingInfoList and offsetToSI-Used is configured:
3> determine the number m which corresponds to the number of SI messages with an associated si-Periodicity of 8 radio frames (80 ms), configured by schedulingInfoList in SIB1;
3> for the concerned SI message, determine the number n which corresponds to the order of entry in the list of SI messages configured by posSchedulingInfoList in SIB1;
3> determine the integer value x = m × w + (n – 1) × w, where w is the si-WindowLength;
3> the SI-window starts at the slot #a, where a = x mod N, in the radio frame for which SFN mod T = FLOOR(x/N) +8, where T is the posSI-Periodicity of the concerned SI message and N is the number of slots in a radio frame as specified in TS 38.211 [16];
1> receive the PDCCH containing the scheduling RNTI, i.e. SI-RNTI in the PDCCH monitoring occasion(s) for SI message acquisition, from the start of the SI-window and continue until the end of the SI-window whose absolute length in time is given by si-WindowLength, or until the SI message was received;
1> if the SI message was not received by the end of the SI-window, repeat reception at the next SI-window occasion for the concerned SI message in the current modification period;
1> if all the SIB(s) and/or posSIB(s) requested in DedicatedSIBRequest message have been acquired:
2> stop timer T350, if running;
NOTE 1: The UE is only required to acquire broadcasted SI message if the UE can acquire it without disrupting unicast or MBS multicast data reception, i.e. the broadcast and unicast/MBS multicast beams are quasi co-located.
NOTE 2: The UE is not required to monitor PDCCH monitoring occasion(s) corresponding to each transmitted SSB in SI-window.
NOTE 3: If the concerned SI message was not received in the current modification period, handling of SI message acquisition is left to UE implementation.
NOTE 4: A UE in RRC_CONNECTED may stop the PDCCH monitoring during the SI window for the concerned SI message when the requested SIB(s) are acquired.
NOTE 5: A UE capable of NR sidelink communication/discovery and configured by upper layers to perform NR sidelink communication/discovery on a frequency, may acquire SIB12 or SystemInformationBlockType28 from a cell other than current serving cell (for RRC_INACTIVE or RRC_IDLE) or current PCell (for RRC_CONNECTED), if SIB12 of current serving cell (for RRC_INACTIVE or RRC_IDLE) or current PCell (for RRC_CONNECTED) does not provide configuration for NR sidelink communication/discovery for the frequency, and if the other cell providing configuration for NR sidelink communication/discovery for the frequency meets the S-criteria as defined in TS 38.304 [20] or TS 36.304 [27].
1> perform the actions for the acquired SI message as specified in clause 5.2.2.4.

## 5.2.2.3.3 Request for on demand system information

The UE shall, while SDT procedure is not ongoing:
1> if SIB1 includes si-SchedulingInfo containing si-RequestConfigSUL-MSG1-Repetition and criteria to select supplementary uplink as defined in TS 38.321[3], clause 5.1.1 and criteria to apply MSG1 repetition as defined in TS 38.321[3], clause 5.1.1e for the concerned si-RequestConfigSUL-MSG1-Repetition are met:
2> trigger the lower layer to initiate the Random Access procedure on supplementary uplink in accordance with TS 38.321 [3] using the PRACH preamble(s) and PRACH resource(s) associated with the applicable MSG1 repetition number in si-RequestConfigSUL-MSG1-Repetition corresponding to the SI message(s) that the UE requires to operate within the cell, and for which si-BroadcastStatus is set to notBroadcasting;
2> if acknowledgement for SI request is received from lower layers:
3> acquire the requested SI message(s) as defined in clause 5.2.2.3.2, immediately;
1> else if the UE is an (e)RedCap UE and if initialUplinkBWP-RedCap is configured in UplinkConfigCommonSIB and if SIB1 includes si-SchedulingInfo containing si-RequestConfigRedCap-MSG1-Repetition and criteria to select normal uplink as defined in TS 38.321[3], clause 5.1.1 and criteria to apply MSG1 repetition as defined in TS 38.321[3], clause 5.1.1e for the concerned si-RequestConfigRedCap-MSG1-Repetition are met:
2> trigger the lower layer to initiate the Random Access procedure on normal uplink in accordance with TS 38.321 [3] using the PRACH preamble(s) and PRACH resource(s) associated with the applicable MSG1 repetition number in si-RequestConfigRedCap-MSG1-Repetition corresponding to the SI message(s) that the UE requires to operate within the cell, and for which si-BroadcastStatus is set to notBroadcasting;
2> if acknowledgement for SI request is received from lower layers:
3> acquire the requested SI message(s) as defined in clause 5.2.2.3.2, immediately;
1> else if SIB1 includes si-SchedulingInfo containing si-RequestConfigSUL and criteria to select supplementary uplink as defined in TS 38.321[3], clause 5.1.1 is met:
2> trigger the lower layer to initiate the Random Access procedure on supplementary uplink in accordance with TS 38.321 [3] using the PRACH preamble(s) and PRACH resource(s) in si-RequestConfigSUL corresponding to the SI message(s) that the UE requires to operate within the cell, and for which si-BroadcastStatus is set to notBroadcasting;
2> if acknowledgement for SI request is received from lower layers:
3> acquire the requested SI message(s) as defined in clause 5.2.2.3.2, immediately;
1> else if the UE is an (e)RedCap UE and if initialUplinkBWP-RedCap is configured in UplinkConfigCommonSIB and if SIB1 includes si-SchedulingInfo containing si-RequestConfigRedCap and criteria to select normal uplink as defined in TS 38.321[3], clause 5.1.1 is met:
2> trigger the lower layer to initiate the Random Access procedure on normal uplink in accordance with TS 38.321 [3] using the PRACH preamble(s) and PRACH resource(s) in si-RequestConfigRedcap corresponding to the SI message(s) that the UE requires to operate within the cell, and for which si-BroadcastStatus is set to notBroadcasting;
2> if acknowledgement for SI request is received from lower layers:
3> acquire the requested SI message(s) as defined in clause 5.2.2.3.2, immediately;
1> else:
2> if the UE is neither a RedCap nor an eRedCap UE and if SIB1 includes si-SchedulingInfo containing si-RequestConfigMSG1-Repetition and criteria to select normal uplink as defined in TS 38.321 [3], clause 5.1.1 and to apply MSG1 repetition as defined in TS 38.321[3], clause 5.1.1e for the concerned si-RequestConfigMSG1-Repetition are met; or
2> if the UE is an (e)RedCap UE and if initialUplinkBWP-RedCap is not configured in UplinkConfigCommonSIB and if SIB1 includes si-SchedulingInfo containing si-RequestConfigMSG1-Repetition and criteria to select normal uplink as defined in TS 38.321 [3], clause 5.1.1 and to apply MSG1 repetition as defined in TS 38.321[3], clause 5.1.1e for the concerned si-RequestConfigMSG1-Repetition are met:
3> trigger the lower layer to initiate the Random Access procedure on normal uplink in accordance with TS 38.321 [3] using the PRACH preamble(s) and PRACH resource(s) associated with the applicable MSG1 repetition number in si-RequestConfigMSG1-Repetition corresponding to the SI message(s) that the UE requires to operate within the cell, and for which si-BroadcastStatus is set to notBroadcasting;
3> if acknowledgement for SI request is received from lower layers:
4> acquire the requested SI message(s) as defined in clause 5.2.2.3.2, immediately;
2> else if the UE is neither a RedCap nor an eRedCap UE and if SIB1 includes si-SchedulingInfo containing si-RequestConfig and criteria to select normal uplink as defined in TS 38.321[3], clause 5.1.1 is met; or
2> if the UE is an (e)RedCap UE and if initialUplinkBWP-RedCap is not configured in UplinkConfigCommonSIB and if SIB1 includes si-SchedulingInfo containing si-RequestConfig and criteria to select normal uplink as defined in TS 38.321[3], clause 5.1.1 is met:
3> trigger the lower layer to initiate the Random Access procedure on normal uplink in accordance with TS 38.321 [3] using the PRACH preamble(s) and PRACH resource(s) in si-RequestConfig corresponding to the SI message(s) that the UE requires to operate within the cell, and for which si-BroadcastStatus is set to notBroadcasting;
3> if acknowledgement for SI request is received from lower layers:
4> acquire the requested SI message(s) as defined in clause 5.2.2.3.2, immediately;
2> else:
3> apply the default L1 parameter values as specified in corresponding physical layer specifications except for the parameters for which values are provided in SIB1;
3> apply the default MAC Cell Group configuration as specified in 9.2.2;
3> apply the timeAlignmentTimerCommon included in SIB1;
3> apply the CCCH configuration as specified in 9.1.1.2;
3> initiate transmission of the RRCSystemInfoRequest message with rrcSystemInfoRequest in accordance with 5.2.2.3.4;
3> if acknowledgement for RRCSystemInfoRequest message with rrcSystemInfoRequest is received from lower layers:
4> acquire the requested SI message(s) as defined in clause 5.2.2.3.2, immediately;
1> if cell reselection occurs while waiting for the acknowledgment for SI request from lower layers:
2> reset MAC;
2> if SI request is based on RRCSystemInfoRequest message with rrcSystemInfoRequest:
3> release RLC entity for SRB0.
NOTE: After RACH failure for SI request it is up to UE implementation when to retry the SI request.

## 5.2.2.3.3a Request for on demand positioning system information

The UE shall, while SDT procedure is not ongoing:
1> if SIB1 includes posSI-SchedulingInfo containing posSI-RequestConfigSUL-MSG1-Repetition and criteria to select supplementary uplink as defined in TS 38.321[3], clause 5.1.1 and criteria to apply MSG1 repetition as defined in TS 38.321[3], clause 5.1.1e for the concerned posSI-RequestConfigSUL-MSG1-Repetition are met:
2> trigger the lower layer to initiate the Random Access procedure on supplementary uplink in accordance with TS 38.321 [3] using the PRACH preamble(s) and PRACH resource(s) associated with the applicable MSG1 repetition number in posSI-RequestConfigSUL-MSG1-Repetition corresponding to the SI message(s) that the UE upper layers require for positioning operations, and for which posSI-BroadcastStatus in posSchedulingInfoList in posSI-SchedulingInfo or si-BroadcastStatus of the type2 SIB configured by schedulingInfoList2 in si-SchedulingInfo-v1700, if present, is set to notBroadcasting;
2> if acknowledgement for SI request is received from lower layers:
3> acquire the requested SI message(s) as defined in clause 5.2.2.3.2, immediately;
1> else if the UE is an (e)RedCap UE and if initialUplinkBWP-RedCap is configured in UplinkConfigCommonSIB and if SIB1 includes posSI-SchedulingInfo containing posSI-RequestConfigRedCap-MSG1-Repetition and criteria to select normal uplink as defined in TS 38.321[3], clause 5.1.1 and criteria to apply MSG1 repetition as defined in TS 38.321[3], clause 5.1.1e for the concerned posSI-RequestConfigRedCap-MSG1-Repetition are met:
2> trigger the lower layer to initiate the Random Access procedure on normal uplink in accordance with TS 38.321 [3] using the PRACH preamble(s) and PRACH resource(s) associated with the applicable MSG1 repetition number in posSI-RequestConfigRedCap-MSG1-Repetition corresponding to the SI message(s) that the UE upper layers require for positioning operations, and for which posSI-BroadcastStatus in posSchedulingInfoList in posSI-SchedulingInfo or si-BroadcastStatus of the type2 SIB configured by schedulingInfoList2 in si-SchedulingInfo-v1700, if present, is set to notBroadcasting;
2> if acknowledgement for SI request is received from lower layers:
3> acquire the requested SI message(s) as defined in clause 5.2.2.3.2, immediately;
1> else if SIB1 includes posSI-SchedulingInfo containing posSI-RequestConfigSUL and criteria to select supplementary uplink as defined in TS 38.321[3], clause 5.1.1 is met:
2> trigger the lower layer to initiate the Random Access procedure on supplementary uplink in accordance with TS 38.321 [3] using the PRACH preamble(s) and PRACH resource(s) in posSI-RequestConfigSUL corresponding to the SI message(s) that the UE upper layers require for positioning operations, and for which posSI-BroadcastStatus in posSchedulingInfoList in posSI-SchedulingInfo or si-BroadcastStatus of the type2 SIB configured by schedulingInfoList2 in si-SchedulingInfo-v1700, if present, is set to notBroadcasting;
2> if acknowledgement for SI request is received from lower layers:
3> acquire the requested SI message(s) as defined in clause 5.2.2.3.2, immediately;
1> else if the UE is an (e)RedCap UE and if initialUplinkBWP-RedCap is configured in UplinkConfigCommonSIB and if SIB1 includes posSI-SchedulingInfo containing posSI-RequestConfigRedCap and criteria to select normal uplink as defined in TS 38.321[3], clause 5.1.1 is met:
2> trigger the lower layer to initiate the Random Access procedure on normal uplink in accordance with TS 38.321 [3] using the PRACH preamble(s) and PRACH resource(s) in posSI-RequestConfigRedCap corresponding to the SI message(s) that the UE upper layers require for positioning operations, and for which posSI-BroadcastStatus in posSchedulingInfoList in posSI-SchedulingInfo or si-BroadcastStatus of the type2 SIB configured by schedulingInfoList2 in si-SchedulingInfo-v1700, if present, is set to notBroadcasting;
2> if acknowledgement for SI request is received from lower layers:
3> acquire the requested SI message(s) as defined in clause 5.2.2.3.2, immediately;
1> else:
2> if the UE is neither a RedCap nor an eRedCap UE and if SIB1 includes posSI-SchedulingInfo containing posSI-RequestConfigMSG1-Repetition and criteria to select normal uplink as defined in TS 38.321 [3], clause 5.1.1 and to apply MSG1 repetition as defined in TS 38.321[3], clause 5.1.1e for the concerned posSI-RequestConfigMSG1-Repetition are met; or
2> if the UE is an (e)RedCap UE and if initialUplinkBWP-RedCap is not configured in UplinkConfigCommonSIB and if SIB1 includes posSI-SchedulingInfo containing posSI-RequestConfigMSG1-Repetition and criteria to select normal uplink as defined in TS 38.321 [3], clause 5.1.1, and to apply MSG1 repetition as defined in TS 38.321[3], clause 5.1.1e for the concerned posSI-RequestConfigMSG1-Repetition are met:
3> trigger the lower layer to initiate the Random Access procedure on normal uplink in accordance with TS 38.321 [3] using the PRACH preamble(s) and PRACH resource(s) associated with the applicable MSG1 repetition number in posSI-RequestConfigMSG1-Repetition corresponding to the SI message(s) that the UE upper layers require for positioning operations, and for which posSI-BroadcastStatus in posSchedulingInfoList in posSI-SchedulingInfo or si-BroadcastStatus of the type2 SIB configured by schedulingInfoList2 in si-SchedulingInfo-v1700, if present, is set to notBroadcasting;
3> if acknowledgement for SI request is received from lower layers:
4> acquire the requested SI message(s) as defined in clause 5.2.2.3.2, immediately;
2> else if the UE is neither a RedCap nor an eRedCap UE and if SIB1 includes posSI-SchedulingInfo containing posSI-RequestConfig and criteria to select normal uplink as defined in TS 38.321[3], clause 5.1.1 is met; or
2> if the UE is an (e)RedCap UE and if initialUplinkBWP-RedCap is not configured in UplinkConfigCommonSIB and if SIB1 includes posSI-SchedulingInfo containing posSI-RequestConfig and criteria to select normal uplink as defined in TS 38.321[3], clause 5.1.1 is met:
3> trigger the lower layer to initiate the Random Access procedure on normal uplink in accordance with TS 38.321 [3] using the PRACH preamble(s) and PRACH resource(s) in posSI-RequestConfig corresponding to the SI message(s) that the UE upper layers require for positioning operations, and for which posSI-BroadcastStatus in posSchedulingInfoList in posSI-SchedulingInfo or si-BroadcastStatus of the type2 SIB configured by schedulingInfoList2 in si-SchedulingInfo-v1700, if present, is set to notBroadcasting;
3> if acknowledgement for SI request is received from lower layers:
4> acquire the requested SI message(s) as defined in clause 5.2.2.3.2, immediately;
2> else:
3> apply the default L1 parameter values as specified in corresponding physical layer specifications except for the parameters for which values are provided in SIB1;
3> apply the default MAC Cell Group configuration as specified in 9.2.2;
3> apply the timeAlignmentTimerCommon included in SIB1;
3> apply the CCCH configuration as specified in 9.1.1.2;
3> initiate transmission of the RRCSystemInfoRequest message with rrcPosSystemInfoRequest in accordance with 5.2.2.3.4;
3> if acknowledgement for RRCSystemInfoRequest message with rrcPosSystemInfoRequest is received from lower layers:
4> acquire the requested SI message(s) as defined in clause 5.2.2.3.2, immediately;
1> if cell reselection occurs while waiting for the acknowledgment for SI request from lower layers:
2> reset MAC;
2> if SI request is based on RRCSystemInfoRequest message with rrcPosSystemInfoRequest:
3> release RLC entity for SRB0.
NOTE: After RACH failure for SI request it is up to UE implementation when to retry the SI request.

## 5.2.2.3.3b Request for on-demand SIB1

The UE shall, while SDT procedure is not ongoing:
1> if the UE supports one or more of the frequency bands indicated in the frequencyBandList in od-SIB1-Config of this cell for TDD, or one or more of the frequency bands indicated in the ul-frequencyBandList in sib1-RequestConfig of this cell for FDD, and they are not downlink only bands, and
1> if the UE supports at least one additionalSpectrumEmission in the nr-NS-PmaxList for a supported band in the frequencyBandList in the od-SIB1-Config for TDD, or a supported band ul-frequencyBandList in the sib1-RequestConfig for FDD, and
1> if the UE supports an uplink channel bandwidth with a maximum transmission bandwidth configuration (see TS 38.101-1 [15], TS 38.101-2 [39], and TS 38.101-5 [75]) which
- is smaller than or equal to the carrierBandwidth in the sib1-RequestConfig, and which
- is wider than or equal to the bandwidth indicated by locationAndBandwidth in the sib1-RequestConfig:
2> apply the first listed additionalSpectrumEmission which it supports among the values included in nr-NS-PmaxList within the frequencyBandList in the od-SIB1-Config for TDD or ul-frequencyBandList in sib1-RequestConfig for FDD;
2> if the additionalPmax is present in the same entry of the selected additionalSpectrumEmission within nr-NS-PmaxList:
3> apply the additionalPmax for UL;
2> else:
3> apply the p-Max in sib1-RequestConfig for UL;
2> if od-SIB1-Config for this cell in stored valid version of SIB26 includes sib1-RequestConfigSUL; and
2> if the UE supports one or more of the frequency bands indicated by the ul-frequencyBandList in the sib1-RequestConfigSUL; and
2> if the UE supports at least one additionalSpectrumEmission in the nr-NS-PmaxList for a supported supplementary uplink band; and
2> if the UE supports an uplink channel bandwidth with a maximum transmission bandwidth configuration (see TS 38.101-1 [15] and TS 38.101-2 [39]) which
- is smaller than or equal to the carrierBandwidth in the sib1-RequestConfigSUL and which
- is wider than or equal to the bandwidth indicated by locationAndBandwidth in the sib1-RequestConfigSUL:
3> consider supplementary uplink as configured for this cell for SIB1 request.
3> apply the first listed additionalSpectrumEmission which it supports among the values included in nr-NS-PmaxList within ul-frequencyBandList in sib1-RequestConfigSUL;
3> if the additionalPmax is present in the same entry of the selected additionalSpectrumEmission within nr-NS-PmaxList:
4> apply the additionalPmax for SUL;
3> else:
4> apply the p-Max in sib1-RequestConfigSUL for SUL;
1> else:
2> consider the cell as barred in accordance with TS 38.304 [20]; and
2> perform cell re-selection to other cells on the same frequency as the barred cell as if intraFreqReselection is set to notAllowed as specified in TS 38.304 [20];
2> the procedure ends.
1> if criteria to select normal uplink as defined in TS 38.321[3], clause 5.1.1 is met:
2> trigger the lower layer to initiate the Random Access procedure on normal uplink in accordance with TS 38.321 [3] using the PRACH preamble(s) and PRACH resource(s) in sib1-RequestConfig included in od-sib1-Config for this cell in stored valid version of SIB26;
3> if indication that maximum number of PRACH attempts as configured in sib1-RequestConfig is reached is received from lower layers as defined in TS 38.321 [3]:
4> perform the actions as specified in clause 5.2.2.5.
3> if acknowledgement for SIB1 request is received from lower layers:
4> acquire the requested SIB1 message as defined in as specified in TS 38.213 [13], clause 23, immediately;
4> upon acquiring SIB1, perform the actions specified in clause 5.2.2.4.2;
1> if od-SIB1-Config for this cell in stored valid version of SIB26 includes sib1-RequestConfigSUL and criteria to select supplementary uplink as defined in TS 38.321[3], clause 5.1.1 is met:
2> trigger the lower layer to initiate the Random Access procedure on supplementary uplink in accordance with TS 38.321 [3] using the PRACH preamble(s) and PRACH resource(s) in sib1-RequestConfigSUL included in od-sib1-Config for this cell in stored valid version of SIB26;
3> if indication that maximum number of PRACH attempts as configured in sib1-RequestConfigSUL is reached is received from lower layers as defined in TS 38.321 [3]:
4> perform the actions as specified in clause 5.2.2.5.
3> if acknowledgement for SIB1 request is received from lower layers:
4> acquire the requested SIB1 message as defined in as specified in TS 38.213 [13], clause 23, immediately;
4> upon acquiring SIB1, perform the actions specified in clause 5.2.2.4.2;
1> if cell reselection occurs while waiting for the acknowledgment for SIB1 request from lower layers:
2> reset MAC;
1> if the UE is unable to acquire the SIB1:
2> perform the actions as specified in clause 5.2.2.5.

## 5.2.2.3.4 Actions related to transmission of RRCSystemInfoRequest message

The UE shall set the contents of RRCSystemInfoRequest message as follows:
1> if the procedure is triggered to request the required SI message(s) other than positioning:
2> set the requested-SI-List to indicate the SI message(s) that the UE requires to operate within the cell, and for which si-BroadcastStatus is set to notBroadcasting;
1> else if the procedure is triggered to request the required SI message(s) for positioning:
2> set the requestedPosSI-List to indicate the SI message(s) that the UE upper layers require for positioning operations, and for which posSI-BroadcastStatus in posSchedulingInfoList in posSI-SchedulingInfo or si-BroadcastStatus of the type2 SIB configured by schedulingInfoList2 in si-SchedulingInfo-v1700, if present, is set to notBroadcasting.
The UE shall submit the RRCSystemInfoRequest message to lower layers for transmission.

## 5.2.2.3.5 Acquisition of SIB(s) or posSIB(s) in RRC_CONNECTED

The UE shall:
1> if the UE is in RRC_CONNECTED with an active BWP not configured with common search space with the field searchSpaceOtherSystemInformation and the UE has not stored a valid version of a SIB or posSIB, in accordance with clause 5.2.2.2.1, of one or several required SIB(s) or posSIB(s) in accordance with clause 5.2.2.1, or
1> if the UE is in RRC_CONNECTED and acting as a L2 U2N Remote UE and the UE has not stored a valid version of a SIB, in accordance with clause 5.2.2.2.1, of one or several required SIB(s) in accordance with clause 5.2.2.1:
2> for the SI message(s) that, according to the si-SchedulingInfo or posSI-SchedulingInfo in the stored SIB1, contain at least one required SIB or requested posSIB:
3> if onDemandSIB-Request is configured and timer T350 is not running:
4> initiate transmission of the DedicatedSIBRequest message in accordance with 5.2.2.3.6;
4> start timer T350 with the timer value set to the onDemandSIB-RequestProhibitTimer;
1> else if the UE is in RRC_CONNECTED with an active BWP configured with common search space with the field searchSpaceOtherSystemInformation and the UE has not stored a valid version of a SIB or posSIB, in accordance with clause 5.2.2.2.1, of one or several required SIB(s) or posSIB(s) in accordance with clause 5.2.2.1:
2> if ssb-SubcarrierOffset indicates that SIB1 is not scheduled in the cell and if the UE has a stored valid version of od-sib1-Config for this cell:
3> a UE supporting OD-SIB1 considers the si-BroadcastStatus in the stored SIB1 as the latest one;
2> for the SI message(s) that, according to the si-SchedulingInfo in the stored SIB1, contain at least one required SIB and for which si-BroadcastStatus is set to broadcasting:
3> acquire the SI message(s) as defined in clause 5.2.2.3.2;
2> for the SI message(s) that, according to the si-SchedulingInfo in the stored SIB1, contain at least one required SIB and for which si-BroadcastStatus is set to notBroadcasting:
3> if onDemandSIB-Request is configured and timer T350 is not running:
4> initiate transmission of the DedicatedSIBRequest message in accordance with 5.2.2.3.6;
4> start timer T350 with the timer value set to the onDemandSIB-RequestProhibitTimer;
4> acquire the requested SI message(s) corresponding to the requested SIB(s) as defined in clause 5.2.2.3.2.
2> for the SI message(s) that, according to the posSI-SchedulingInfo or si-SchedulingInfo-v1700, if present, in the stored SIB1, contain at least one requested posSIB and for which posSI-BroadcastStatus in posSchedulingInfoList in posSI-SchedulingInfo or si-BroadcastStatus of the type2 SIB configured by schedulingInfoList2 in si-SchedulingInfo-v1700, if present, is set to broadcasting:
3> acquire the SI message(s) as defined in clause 5.2.2.3.2;
2> for the SI message(s) that, according to the posSI-SchedulingInfo or si-SchedulingInfo-v1700, if present, in the stored SIB1, contain at least one requested posSIB and for which posSI-BroadcastStatus in posSchedulingInfoList in posSI-SchedulingInfo or si-BroadcastStatus of the type2 SIB configured by schedulingInfoList2 in si-SchedulingInfo-v1700, if present, is set to notBroadcasting:
3> if onDemandSIB-Request is configured and timer T350 is not running:
4> initiate transmission of the DedicatedSIBRequest message in accordance with 5.2.2.3.6;
4> start timer T350 with the timer value set to the onDemandSIB-RequestProhibitTimer;
4> acquire the requested SI message(s) corresponding to the requested posSIB(s) as defined in clause 5.2.2.3.2.
NOTE: UE may include on demand request for SIB and/or posSIB(s) in the same DedicatedSIBRequest message.

## 5.2.2.3.6 Actions related to transmission of DedicatedSIBRequest message

The UE shall set the contents of DedicatedSIBRequest message as follows:
1> if the procedure is triggered to request the required SIB(s):
2> include requestedSIB-List in the onDemandSIB-RequestList to indicate the requested SIB(s);
1> if the procedure is triggered to request the required posSIB(s):
2> if onDemandPosSIB-RequestCtrlParam is configured:
3> if periodic delivery of the posSIB(s) is required by the upper layers; or
3> if the periodic delivery previously requested is no longer required by the upper layers:
4> include the posSIB(s) in the requestedPeriodicAD-PosSIB-List-r19 and set the deliveryStatusReq to the requirement for the posSIB(s) by the upper layers;
3> else:
4> include the posSIB(s) in the requestedPosSIB-List-r16 in the onDemandSIB-RequestList to indicate the requested posSIB(s);
2> else:
3> include the posSIB(s) in the requestedPosSIB-List-r16 in the onDemandSIB-RequestList to indicate the requested posSIB(s).
The UE shall submit the DedicatedSIBRequest message to lower layers for transmission.

