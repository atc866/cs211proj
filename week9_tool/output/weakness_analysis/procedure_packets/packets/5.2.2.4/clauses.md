# TS 38.331 v19.3.0 — 5.2.2.4 Actions upon receipt of System Information

## 5 Procedures



## 5.2 System information



## 5.2.2 System information acquisition



## 5.2.2.4 Actions upon receipt of System Information



## 5.2.2.4.1 Actions upon reception of the MIB

Upon receiving the MIB the UE shall:
1> store the acquired MIB;
1> if the UE is in RRC_IDLE or in RRC_INACTIVE, or if the UE is in RRC_CONNECTED while T311 is running:
2> if the access is not for NTN or the UE is not capable of NTN; and
2> if the UE does not support nes-CellDTX-DRX; and
2> if the access is not for ATG or the UE is not capable of ATG; and
2> if the UE is not IAB-MT; and
2> if the UE is not NCR-MT; and
2> if the cellBarred in the acquired MIB is set to barred:
3> if the UE is an (e)RedCap UE or a 2Rx XR UE and if ssb-SubcarrierOffset indicates SIB1 is transmitted in the cell (TS 38.213 [13]):
4> acquire the SIB1, which is scheduled as specified in TS 38.213 [13];
3> consider the cell as barred in accordance with TS 38.304 [20];
3> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20];
2> else:
3> apply the received systemFrameNumber, pdcch-ConfigSIB1, subCarrierSpacingCommon, ssb-SubcarrierOffset and dmrs-TypeA-Position.
NOTE 1: A UE capable of NTN access should acquire SIB1 to determine whether the cell is an NTN cell.
NOTE 2: A UE capable of ATG access should acquire SIB1 to determine whether the cell is an ATG cell.
NOTE 3: A UE indicating any of the values in nes-CellDTX-DRX should acquire SIB1 to determine the cell barring status when the cellBarred in MIB is set to barred.

## 5.2.2.4.2 Actions upon reception of the SIB1

Upon receiving the SIB1 the UE shall:
1> store the acquired SIB1;
1> if the access is for NTN:
2> if the UE is in RRC_IDLE or in RRC_INACTIVE, or if the UE is in RRC_CONNECTED while T311 is running:
3> if the cellBarredNTN in the acquired SIB1 is set to barred or the cellBarredNTN is not included in the acquired SIB1:
4> consider the cell as barred in accordance with TS 38.304 [20];
4> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20], upon which the procedure ends;
3> if the UE is a fixed VSAT UE and the cellBarredFixedVSAT in the acquired SIB1 is set to barred or the cellBarredFixedVSAT is not included in the acquired SIB1, or
3> if the UE is a mobile VSAT UE and the cellBarredMobileVSAT in the acquired SIB1 is set to barred or the cellBarredMobileVSAT is not included in the acquired SIB1:
4> consider the cell as barred in accordance with TS 38.304 [20];
4> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20], upon which the procedure ends;
1> if the access is for ATG:
2> if the UE is in RRC_IDLE or in RRC_INACTIVE, or if the UE is in RRC_CONNECTED while T311 is running; and
2> if the cellBarredATG in the acquired SIB1 is set to barred or the cellBarredATG is not included in the acquired SIB1:
3> consider the cell as barred in accordance with TS 38.304 [20];
3> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20], upon which the procedure ends;
1> if the UE is a RedCap UE and it is in RRC_IDLE or in RRC_INACTIVE, or if the RedCap UE is in RRC_CONNECTED while T311 is running:
2> if intraFreqReselectionRedCap is not present in SIB1; or
2> if the halfDuplexRedCapAllowed is not present in the acquired SIB1 and the UE supports only half-duplex FDD operation:
3> consider the cell as barred in accordance with TS 38.304 [20];
3> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20], upon which the procedure ends;
2> else:
3> if the cellBarredRedCap1Rx is present in the acquired SIB1 and is set to barred and the UE supports 1 Rx branch; or
3> if the cellBarredRedCap2Rx is present in the acquired SIB1 and is set to barred and the UE supports 2 Rx branches:
4> evaluate the cell barring criteria in accordance with TS 38.304 [20];
4> if the cell is considered as barred;
5> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20], upon which the procedure ends;
1> if the UE is a 2Rx XR UE and is in RRC_IDLE or in RRC_INACTIVE, or if the 2Rx XR UE is in RRC_CONNECTED while T311 is running:
2> if the cellBarred2RxXR is present in the acquired SIB1:
3> evaluate the cell barring criteria in accordance with TS 38.304 [20];
3> if the cell is considered as barred;
4> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20] upon which the procedure ends;
1> if the UE supports nes-CellDTX-DRX and it is in RRC_IDLE or in RRC_INACTIVE, or if the UE supporting nes-CellDTX-DRX is in RRC_CONNECTED while T311 is running:
2> if cellBarred in the acquired MIB is set to barred:
3> if cellBarredNES is absent in the acquired SIB1:
4> consider the cell as barred in accordance with TS 38.304 [20];
4> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20], upon which the procedure ends;
1> if the UE is an eRedCap UE and it is in RRC_IDLE or in RRC_INACTIVE, or if the eRedCap UE is in RRC_CONNECTED while T311 is running:
2> if intraFreqReselection-eRedCap is not present in SIB1; or
2> if the halfDuplexRedCapAllowed is not present in the acquired SIB1 and the UE supports only half-duplex FDD operation:
3> consider the cell as barred in accordance with TS 38.304 [20];
3> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20], upon which the procedure ends;
2> else:
3> if the cellBarred-eRedCap1Rx is present in the acquired SIB1 and is set to barred and the UE supports 1 Rx branch; or
3> if the cellBarred-eRedCap2Rx is present in the acquired SIB1 and is set to barred and the UE supports 2 Rx branches:
4> evaluate the cell barring criteria in accordance with TS 38.304 [20];
4> if the cell is considered as barred;
5> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20] upon which the procedure ends;
1> if the cellAccessRelatedInfo contains an entry of a selected SNPN or PLMN and in case of PLMN the UE is either allowed or instructed to access the PLMN via a cell for which at least one CAG ID is broadcast:
2> in the remainder of the procedures use npn-IdentityList, trackingAreaCode, and cellIdentity for the cell as received in the corresponding entry of npn-IdentityInfoList containing the selected PLMN or SNPN;
1> else if the cellAccessRelatedInfo contains an entry with the PLMN-Identity of the selected PLMN:
2> in the remainder of the procedures use plmn-IdentityList, trackingAreaCode, trackingAreaList, and cellIdentity for the cell as received in the corresponding PLMN-IdentityInfo containing the selected PLMN;
1> if the UE in RRC_INACTIVE is configured for feature(s) that it does not support in current serving cell:
2> not use the corresponding configuration in current serving cell;
NOTE 0: The requirement above applies only to UE that indicates different support of UE capabilities for TN and NTN.
1> if in RRC_CONNECTED while T311 is not running:
2> disregard the frequencyBandList, if received, while in RRC_CONNECTED;
2> forward the cellIdentity to upper layers;
2> forward the trackingAreaCode to upper layers, if included;
2> forward the trackingAreaList to upper layers, if included;
2> forward the received posSIB-MappingInfo to upper layers, if included;
2> apply the configuration included in the servingCellConfigCommon;
2> if the UE has a stored valid version of a SIB or posSIB, in accordance with clause 5.2.2.2.1, that the UE requires to operate within the cell in accordance with clause 5.2.2.1:
3> use the stored version of the required SIB or posSIB;
2> else:
3> acquire the required SIB or posSIB requested by upper layer as defined in clause 5.2.2.3.5;
NOTE 1: Void.
1> else:
2> if the UE supports one or more of the frequency bands indicated in the frequencyBandList or frequencyBandListAerial for downlink for TDD, or one or more of the frequency bands indicated in the frequencyBandList or frequencyBandListAerial for uplink for FDD, and they are not downlink only bands, and
2> if the UE is IAB-MT or wide area NCR-MT (see TS 38.106 [79]) or supports at least one additionalSpectrumEmission in the nr-NS-PmaxList or nr-NS-PmaxListAerial for a supported band in the downlink for TDD, or a supported band in uplink for FDD, and
2> if the UE supports an uplink channel bandwidth with a maximum transmission bandwidth configuration (see TS 38.101-1 [15], TS 38.101-2 [39], and TS 38.101-5 [75]) which
- is smaller than or equal to the carrierBandwidth (indicated in uplinkConfigCommon for the SCS of the initial uplink BWP or, for (e)RedCap UE, of the RedCap-specific initial uplink BWP if configured), and which
- is wider than or equal to the bandwidth of the initial uplink BWP or, for (e)RedCap UE, of the RedCap-specific initial uplink BWP if configured, and
2> if the UE supports a downlink channel bandwidth with a maximum transmission bandwidth configuration (see TS 38.101-1 [15], TS 38.101-2 [39], and TS 38.101-5 [75]) which
- is smaller than or equal to the carrierBandwidth (indicated in downlinkConfigCommon for the SCS of the initial downlink BWP or, for (e)RedCap UE, of the RedCap-specific initial downlink BWP if configured), and which
- is wider than or equal to the bandwidth of the initial downlink BWP or, for (e)RedCap UE, of the RedCap-specific initial downlink BWP if configured, and
2> if frequencyShift7p5khz is present and the UE supports corresponding 7.5kHz frequency shift on this band; or frequencyShift7p5khz is not present, and
2> if the UE is neither a RedCap nor an eRedCap UE, or for TDD if the UE is an (e)RedCap UE, or for FDD if the UE is an (e)RedCap UE and halfDuplexRedCapAllowed is present, or if the UE is an (e)RedCap UE and the (e)RedCap UE supports full-duplex FDD operation on this band:
3> if neither trackingAreaCode nor trackingAreaList is provided for the selected PLMN nor the registered PLMN nor PLMN of the equivalent PLMN list:
4> consider the cell as barred in accordance with TS 38.304 [20];
4> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20], upon which the procedure ends;
3> else if UE is IAB-MT but not a mobile IAB-MT and if iab-Support is not provided for the selected PLMN nor the registered PLMN nor PLMN of the equivalent PLMN list nor the selected SNPN nor the registered SNPN nor SNPN of the equivalent SNPN list:
4> consider the cell as barred in accordance with TS 38.304 [20];
4> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20], upon which the procedure ends;
3> else if UE is NCR-MT and if ncr-Support is not provided:
4> consider the cell as barred in accordance with TS 38.304 [20];
4> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20], upon which the procedure ends;
3> else if UE is a mobile IAB-MT and if mobileIAB-Support is not provided for the selected PLMN nor the registered PLMN nor PLMN of the equivalent PLMN list nor the selected SNPN nor the registered SNPN nor SNPN of the equivalent SNPN list:
4> consider the cell as barred in accordance with TS 38.304 [20];
4> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20], upon which the procedure ends;
3> else:
4> apply a supported uplink channel bandwidth with a maximum transmission bandwidth which
- is contained within the carrierBandwidth indicated in uplinkConfigCommon for the SCS of the initial uplink BWP or, for (e)RedCap UEs, RedCap-specific initial uplink BWP, if configured, and which
- is wider than or equal to the bandwidth of the initial BWP for the uplink or, for a (e)RedCap UE, of the RedCap-specific initial uplink BWP if configured;
4> apply a supported downlink channel bandwidth with a maximum transmission bandwidth which
- is contained within the carrierBandwidth indicated in downlinkConfigCommon for the SCS of the initial downlink BWP or, for (e)RedCap UEs, RedCap-specific initial downlink BWP, if configured, and which
- is wider than or equal to the bandwidth of the initial BWP for the downlink or, for a (e)RedCap UE, of the RedCap-specific initial downlink BWP if configured;
4> if the UE is aerial UE and it supports at least one frequency band in the frequencyBandListAerial, for FDD from frequencyBandListAerial for uplink, or for TDD from frequencyBandListAerial for downlink, for which SIB1 includes nr-NS-PmaxListAerial and the UE supports at least one of the additionalSpectrumEmission values in the nr-NS-PmaxListAerial:
5> select the first frequency band in the frequencyBandListAerial, for FDD from frequencyBandListAerial for uplink, or for TDD from frequencyBandListAerial for downlink, which the UE supports and for which SIB1 includes nr-NS-PmaxListAerial and the UE supports at least one of the additionalSpectrumEmission values in the nr-NS-PmaxListAerial;
4> else if the UE is aerial UE and it supports at least one frequency band in the frequencyBandListAerial, for FDD from frequencyBandListAerial for uplink, or for TDD from frequencyBandListAerial for downlink, for which SIB1 does not include nr-NS-PmaxListAerial and the UE supports at least one of the additionalSpectrumEmission values in the nr-NS-PmaxList within frequencyBandList for the same NR frequency band number:
5> select the first frequency band in the frequencyBandListAerial, for FDD from frequencyBandListAerial for uplink, or for TDD from frequencyBandListAerial for downlink, which the UE supports and for which SIB1 does not include nr-NS-PmaxListAerial and the UE supports at least one of the additionalSpectrumEmission values in the nr-NS-PmaxList within frequencyBandList for the same NR frequency band number;
4> else if the UE is aerial UE and SIB1 includes frequencyBandListAerial:
5> consider the cell as barred in accordance with TS 38.304 [20];
5> perform cell re-selection to other cells on the same frequency as the barred cell as if intraFreqReselection, or intraFreqReselectionRedCap for RedCap UEs, or intraFreqReselection-eRedCap for eRedCap UEs is set to notAllowed as specified in TS 38.304 [20], upon which the procedure ends;
4> else:
5> select the first frequency band in the frequencyBandList, for FDD from frequencyBandList for uplink, or for TDD from frequencyBandList for downlink, which the UE supports and for which the UE supports at least one of the additionalSpectrumEmission values in nr-NS-PmaxList, if present, and for (e)RedCap UEs in FDD, if the halfDuplexRedCapAllowed is not present, for which the UE supports full-duplex FDD operation;
4> forward the cellIdentity to upper layers;
4> forward the trackingAreaCode to upper layers;
4> forward the trackingAreaList to upper layers, if included;
4> forward the received posSIB-MappingInfo to upper layers, if included;
4> forward the PLMN identity or SNPN identity or PNI-NPN identity to upper layers;
4> if in RRC_INACTIVE and the forwarded information does not trigger message transmission by upper layers:
5> if the serving cell does not belong to the configured ran-NotificationAreaInfo:
6> initiate an RNA update as specified in 5.3.13.8;
5> if configured to receive MBS multicast in RRC_INACTIVE:
6> if SIB24 is not scheduled in SIB1 in the new cell after cell selection (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) or in the cell after cell reselection; or
6> if the PTM configuration is not available on the multicast MCCH in the new cell after cell selection (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) or in the cell after cell reselection for at least one multicast session that the UE has joined and for which the UE was indicated to stop monitoring G-RNTI;
7> initiate RRC connection resume procedure for multicast reception as specified in 5.3.13.1d;
4> forward the ims-EmergencySupport to upper layers, if present;
4> forward the eCallOverIMS-Support to upper layers, if present;
4> forward the UAC-AccessCategory1-SelectionAssistanceInfo or UAC-AC1-SelectAssistInfo for the selected PLMN/SNPN to upper layers, if present and set to a, b or c;
4> if the UE is in SNPN access mode:
5> forward the indicators included in SNPN-AccessInfo with the corresponding SNPN identities to upper layers, if present;
4> apply the configuration included in the servingCellConfigCommon;
4> apply the specified PCCH configuration defined in 9.1.1.3;
4> if the UE has a stored valid version of a SIB, in accordance with clause 5.2.2.2.1, that the UE requires to operate within the cell in accordance with clause 5.2.2.1:
5> use the stored version of the required SIB;
4> if the UE has not stored a valid version of a SIB, in accordance with clause 5.2.2.2.1, of one or several required SIB(s), in accordance with clause 5.2.2.1:
5> for the SI message(s) that, according to the si-SchedulingInfo, contain at least one required SIB and for which si-BroadcastStatus is set to broadcasting:
6> acquire the SI message(s) as defined in clause 5.2.2.3.2;
5> for the SI message(s) that, according to the si-SchedulingInfo, contain at least one required SIB and for which si-BroadcastStatus is set to notBroadcasting:
6> trigger a request to acquire the SI message(s) as defined in clause 5.2.2.3.3;
4> if the UE has a stored valid version of a posSIB, in accordance with clause 5.2.2.2.1, of one or several required posSIB(s), in accordance with clause 5.2.2.1:
5> use the stored version of the required posSIB;
4> if the UE has not stored a valid version of a posSIB, in accordance with clause 5.2.2.2.1, of one or several posSIB(s) in accordance with clause 5.2.2.1:
5> for the SI message(s) that, according to the posSI-SchedulingInfo or si-SchedulingInfo-v1700, if present, contain at least one requested posSIB and for which posSI-BroadcastStatus in posSchedulingInfoList in posSI-SchedulingInfo or si-BroadcastStatus of the type2 SIB configured by schedulingInfoList2 in si-SchedulingInfo-v1700, if present, is set to broadcasting:
6> acquire the SI message(s) as defined in clause 5.2.2.3.2;
5> for the SI message(s) that, according to the posSI-SchedulingInfo or si-SchedulingInfo-v1700, if present, contain at least one requested posSIB for which posSI-BroadcastStatus in posSchedulingInfoList in posSI-SchedulingInfo or si-BroadcastStatus of the type2 SIB configured by schedulingInfoList2 in si-SchedulingInfo-v1700, if present, is set to notBroadcasting:
6> trigger a request to acquire the SI message(s) as defined in clause 5.2.2.3.3a;
4> if the UE is aerial UE and, for the selected frequency band, it supports at least one additionalSpectrumEmission value indicated by nr-NS-PmaxListAerial within frequencyBandListAerial in uplinkConfigCommon for FDD or in downlinkConfigCommon for TDD:
5> apply the first listed additionalSpectrumEmission which it supports among the values indicated by nr-NS-PmaxListAerial for the selected frequency band within frequencyBandListAerial in uplinkConfigCommon for FDD or in downlinkConfigCommon for TDD;
4> else:
5> apply the first listed additionalSpectrumEmission which it supports among the values included in nr-NS-PmaxList within frequencyBandList in uplinkConfigCommon for FDD or in downlinkConfigCommon for TDD;
4> if the additionalPmax is present in the same entry of the selected additionalSpectrumEmission within nr-NS-PmaxList or nr-NS-PmaxListAerial:
5> apply the additionalPmax for UL;
4> else:
5> apply the p-Max in uplinkConfigCommon for UL;
4> if supplementaryUplink is present in servingCellConfigCommon; and
4> if the UE supports one or more of the frequency bands indicated in the frequencyBandList for the supplementaryUplink; and
4> if the UE supports at least one additionalSpectrumEmission in the nr-NS-PmaxList for a supported supplementary uplink band; and
4> if the UE is neither a RedCap nor an eRedCap UE, or for TDD if the UE is an (e)RedCap UE, or for FDD if the UE is an (e)RedCap UE and halfDuplexRedCapAllowed is present, or if the UE is an (e)RedCap UE and the (e)RedCap UE supports full-duplex FDD operation on the frequency bands indicated in the frequencyBandList for the supplementaryUplink; and
4> if the UE supports an uplink channel bandwidth with a maximum transmission bandwidth configuration (see TS 38.101-1 [15] and TS 38.101-2 [39]) which
- is smaller than or equal to the carrierBandwidth (indicated in supplementaryUplink for the SCS of the initial uplink BWP), and which
- is wider than or equal to the bandwidth of the initial uplink BWP of the SUL:
5> consider supplementary uplink as configured in the serving cell;
5> select the first frequency band in the frequencyBandList for the supplementaryUplink which the UE supports and for which the UE supports at least one of the additionalSpectrumEmission values in nr-NS-PmaxList, if present, and for (e)RedCap UEs in FDD, if the halfDuplexRedCapAllowed is not present, for which the UE supports full-duplex FDD operation;
5> apply a supported supplementary uplink channel bandwidth with a maximum transmission bandwidth which
- is contained within the carrierBandwidth (indicated in supplementaryUplink for the SCS of the initial uplink BWP), and which
- is wider than or equal to the bandwidth of the initial BWP of the SUL;
5> apply the first listed additionalSpectrumEmission which it supports among the values included in nr-NS-PmaxList within frequencyBandList for the supplementaryUplink;
5> if the additionalPmax is present in the same entry of the selected additionalSpectrumEmission within nr-NS-PmaxList for the supplementaryUplink:
6> apply the additionalPmax in supplementaryUplink for SUL;
5> else:
6> apply the p-Max in supplementaryUplink for SUL;
NOTE 2: For an out of coverage L2 U2N Remote UE or L2 Intermediate U2N Relay UE in RRC_IDLE or RRC_INACTIVE receiving SIB1 from its connected parent L2 U2N Relay UE, it is up to Remote UE implementation whether to consider and apply the following parameters: frequencyBandList, carrierBandwidth, frequencyShift7p5khz, frequency band, channel bandwidth, the configuration included in the servingCellConfigCommon, the specified PCCH configuration, additionalSpectrumEmission, additionalPmax, and p-Max.
2> else:
3> consider the cell as barred in accordance with TS 38.304 [20]; and
3> perform cell re-selection to other cells on the same frequency as the barred cell as if intraFreqReselection, or intraFreqReselectionRedCap for RedCap UEs, or intraFreqReselection-eRedCap for eRedCap UEs, or intraFreqReselection2RxXR for 2Rx XR UEs is set to notAllowed as specified in TS 38.304 [20];

## 5.2.2.4.3 Actions upon reception of SIB2

Upon receiving SIB2, the UE shall:
1> if in RRC_IDLE or in RRC_INACTIVE or in RRC_CONNECTED while T311 is running:
2> if, for the entry in frequencyBandList with the same index as the frequency band selected in clause 5.2.2.4.2, the UE supports at least one additionalSpectrumEmission in the nr-NS-PmaxList within the frequencyBandList; or
2> if, for the entry in frequencyBandListAerial with the same index as the frequency band selected in clause 5.2.2.4.2, the UE supports at least one additionalSpectrumEmission value indicated by the nr-Ns-PmaxListAerial within the frequencyBandListAerial:
3> if the UE is aerial UE and it supports at least one additionalSpectrumEmission value indicated by nr-NS-PmaxListAerial:
4> apply the first listed additionalSpectrumEmission which it supports among the values indicated by nr-NS-PmaxListAerial;
3> else:
4> apply the first listed additionalSpectrumEmission which it supports among the values included in nr-NS-PmaxList within frequencyBandList;
3> if the additionalPmax is present in the same entry of the selected additionalSpectrumEmission within nr-NS-PmaxList or nr-NS-PmaxListAerial:
4> apply the additionalPmax;
3> else:
4> apply the p-Max;
3> if the UE selects a frequency band (from the procedure in clause 5.2.2.4.2) for the supplementary uplink:
4> if, for the entry in frequencyBandListSUL with the same index as the frequency band selected in clause 5.2.2.4.2, the UE supports at least one additionalSpectrumEmission in the nr-NS-PmaxList within the frequencyBandListSUL:
5> apply the first listed additionalSpectrumEmission which it supports among the values included in nr-NS-PmaxList within frequencyBandListSUL;
5> if the additionalPmax is present in the same entry of the selected additionalSpectrumEmission within nr-NS-PmaxList:
6> apply the additionalPmax;
5> else:
6> apply the p-Max;
4> else:
5> apply the p-Max.
2> else:
3> apply the p-Max;

## 5.2.2.4.4 Actions upon reception of SIB3

No UE requirements related to the contents of this SIB3 apply other than those specified elsewhere e.g. within procedures using the concerned system information, and/ or within the corresponding field descriptions.

## 5.2.2.4.5 Actions upon reception of SIB4

Upon receiving SIB4 the UE shall:
1> if in RRC_IDLE, or in RRC_INACTIVE or in RRC_CONNECTED while T311 is running:
2> for each entry in the interFreqCarrierFreqList:
3> if the UE is neither a RedCap nor an eRedCap UE nor 2Rx XR UE; or
3> if the UE is a RedCap UE and the interFreqCarrierFreqList-v1700 is absent; or
3> if the UE is an eRedCap UE and the interFreqCarrierFreqList-v1800 is absent; or
3> if the UE is a 2Rx XR UE and the interFreqCarrierFreqList-v1800 is absent; or
3> if the UE is a RedCap UE and redCapAccessAllowed is present in interFreqCarrierFreqList-v1700; or
3> if the UE is an eRedCap UE and eRedCapAccessAllowed is present in interFreqCarrierFreqList-v1800; or
3> if the UE is a 2Rx XR UE and accessAllowed2RxXR is present in interFreqCarrierFreqList-v1800:
4> select the first frequency band in the frequencyBandList (or for aerial UE frequencyBandListAerial), and frequencyBandListSUL, if present, which the UE supports and for which the UE supports at least one of the additionalSpectrumEmission values in nr-NS-PmaxList (or for aerial UE as indicated by nr-NS-PmaxListAerial), if present:
4> if, the frequency band selected by the UE in frequencyBandList or frequencyBandListAerial to represent a non-serving NR carrier frequency is not a downlink only band:
5> if, for the selected frequency band, the UE supports at least one additionalSpectrumEmission in the nr-NS-PmaxList within the frequencyBandList; or
5> if, for the selected frequency band, the UE supports at least one additionalSpectrumEmission value indicated by the nr-NS-PmaxListAerial within the frequencyBandListAerial:
6> if the UE is aerial UE and it supports at least one additionalSpectrumEmission value indicated by nr-NS-PmaxListAerial:
7> apply the first listed additionalSpectrumEmission which it supports among the values indicated by nr-NS-PmaxListAerial;
6> else:
7> apply the first listed additionalSpectrumEmission which it supports among the values included in nr-NS-PmaxList within frequencyBandList;
6> if the additionalPmax is present in the same entry of the selected additionalSpectrumEmission within nr-NS-PmaxList or nr-NS-PmaxListAerial:
7> apply the additionalPmax;
6> else:
7> apply the p-Max;
6> if frequencyBandListSUL is present in SIB4 and, for the frequency band selected in frequencyBandListSUL, the UE supports at least one additionalSpectrumEmission in the nr-NS-PmaxList within FrequencyBandListSUL:
7> apply the first listed additionalSpectrumEmission which it supports among the values included in nr-NS-PmaxList within frequencyBandListSUL;
7> if the additionalPmax is present in the same entry of the selected additionalSpectrumEmission within nr-NS-PmaxList:
8> apply the additionalPmax;
7> else:
8> apply the p-Max;
6> else:
7> apply the p-Max;
5> else:
6> apply the p-Max;
1> if in RRC_IDLE or RRC_INACTIVE, and T331 is running:
2> perform the actions as specified in 5.7.8.1a;

## 5.2.2.4.6 Actions upon reception of SIB5

No UE requirements related to the contents of this SIB5 apply other than those specified elsewhere e.g. within procedures using the concerned system information, and/ or within the corresponding field descriptions.

## 5.2.2.4.7 Actions upon reception of SIB6

Upon receiving the SIB6 the UE shall:
1> forward the received warningType, messageIdentifier, serialNumber, and warningAreaCoordinates (if any) to upper layers;

## 5.2.2.4.8 Actions upon reception of SIB7

Upon receiving the SIB7 the UE shall:
1> if there is no current value for messageIdentifier and serialNumber for SIB7; or
1> if either the received value of messageIdentifier or of serialNumber, or of both messageIdentifier and serialNumber are different from the current values of messageIdentifier and serialNumber for SIB7:
2> use the received values of messageIdentifier and serialNumber for SIB7 as the current values of messageIdentifier and serialNumber for SIB7;
2> discard any previously buffered warningMessageSegment;
2> discard any previously buffered warningAreaCoordinatesSegment;
2> if all segments of a warning message and geographical area coordinates (if any) have been received:
3> assemble the warning message from the received warningMessageSegment(s);
3> assemble the geographical area coordinates from the received warningAreaCoordinatesSegment (if any);
3> forward the received warning message, messageIdentifier, serialNumber, dataCodingScheme and geographical area coordinates (if any) to upper layers;
3> stop reception of SIB7;
3> discard the current values of messageIdentifier and serialNumber for SIB7;
2> else:
3> store the received warningMessageSegment;
3> store the received warningAreaCoordinatesSegment (if any);
3> continue reception of SIB7;
1> else if all segments of a warning message and geographical area coordinates (if any) have been received:
2> assemble the warning message from the received warningMessageSegment(s);
2> assemble the geographical area coordinates from the received warningAreaCoordinatesSegment (if any);
2> forward the received complete warning message, messageIdentifier, serialNumber, dataCodingScheme and geographical area coordinates (if any) to upper layers;
2> stop reception of SIB7;
2> discard the current values of messageIdentifier and serialNumber for SIB7;
1> else:
2> store the received warningMessageSegment;
2> store the received warningAreaCoordinatesSegment (if any);
2> continue reception of SIB7;
The UE should discard any stored warningMessageSegment and warningAreaCoordinatesSegment (if any) and the current value of messageIdentifier and serialNumber for SIB7 if the complete warning message has not been assembled within a period of 3 hours.

## 5.2.2.4.9 Actions upon reception of SIB8

Upon receiving the SIB8 the UE shall:
1> if the SIB8 contains a complete warning message and the complete geographical area coordinates (if any):
2> forward the received warning message, messageIdentifier, serialNumber, dataCodingScheme and the geographical area coordinates (if any) to upper layers;
2> continue reception of SIB8;
1> else:
2> if the received values of messageIdentifier and serialNumber are the same (each value is the same) as a pair for which a warning message and the geographical area coordinates (if any) are currently being assembled:
3> store the received warningMessageSegment;
3> store the received warningAreaCoordinatesSegment (if any);
3> if all segments of a warning message and geographical area coordinates (if any) have been received:
4> assemble the warning message from the received warningMessageSegment;
4> assemble the geographical area coordinates from the received warningAreaCoordinatesSegment (if any);
4> forward the received warning message, messageIdentifier, serialNumber, dataCodingScheme and geographical area coordinates (if any) to upper layers;
4> stop assembling a warning message and geographical area coordinates (if any) for this messageIdentifier and serialNumber and delete all stored information held for it;
3> continue reception of SIB8;
2> else if the received values of messageIdentifier and/or serialNumber are not the same as any of the pairs for which a warning message is currently being assembled:
3> start assembling a warning message for this messageIdentifier and serialNumber pair;
3> start assembling the geographical area coordinates (if any) for this messageIdentifier and serialNumber pair;
3> store the received warningMessageSegment;
3> store the received warningAreaCoordinatesSegment (if any);
3> continue reception of SIB8;
The UE should discard warningMessageSegment and warningAreaCoordinatesSegment (if any) and the associated values of messageIdentifier and serialNumber for SIB8 if the complete warning message and the geographical area coordinates (if any) have not been assembled within a period of 3 hours.
NOTE: The number of warning messages that a UE can re-assemble simultaneously is a function of UE implementation.

## 5.2.2.4.10 Actions upon reception of SIB9

Upon receiving SIB9 with referenceTimeInfo, the UE may perform the related actions in clause 5.7.1.3 except for ignoring all further referenceTimeInfo received in SIB9.
Upon receiving SIB9 with eventID-TSS, the UE shall perform the actions below if requested by upper layers:
1> if the UE is NPN capable and the cell is an NPN-only cell:
2> derive a gNB identity from gNB-ID-Length and cellIdentity of the first NPN-IdentityInfo list entry of NPN-IdentityInfoList in SIB1, and derive the plmn-Identity of the first NPN-Identity list entry of NPN-IdentityList in SIB1 included in the first NPN-IdentityInfo list entry of NPN-IdentityInfoList in SIB1, as defined in TS 38.413 [42];
1> else:
2> derive a gNB identity from gNB-ID-Length and cellIdentity of the first PLMN-IdentityInfo list entry of PLMN-IdentityInfoList in SIB1, and derive the plmn-Identity of the first PLMN-IdentityInfo list entry of PLMN-IdentityInfoList in SIB1, as defined in TS 38.413 [42];
1> if VarTSS-Info does not have a storedEventID; or
1> if the storedEventID within VarTSS-Info is different from the eventID-TSS received within SIB9; or
1> if the storedGlobalGnbID within the VarTSS-Info is different from the global gNB identity derived from SIB1:
2> notify upper layers that clockQualityDetailsLevel may have changed;
2> store the eventID-TSS received within SIB9 as the storedEventID within VarTSS-Info;
2> store the global gNB identity derived from SIB1 as the storedGlobalGnbID within VarTSS-Info.

## 5.2.2.4.11 Actions upon reception of SIB10

Upon receiving SIB10, the UE shall:
1> Forward the HRNN-list entries with the corresponding PNI-NPN and SNPN identities to upper layers;

## 5.2.2.4.12 Actions upon reception of SIB11

Upon receiving SIB11, the UE shall:
1> if in RRC_IDLE or RRC_INACTIVE, and T331 is running:
2> perform the actions as specified in 5.7.8.1a;

## 5.2.2.4.13 Actions upon reception of SIB12

Upon receiving SIB12, the UE shall:
1> if the UE has stored at least one segment of SIB12 and the value tag of SIB12 has changed since a previous segment was stored:
2> discard all stored segments;
1> store the segment;
1> if all segments have been received:
2> assemble SIB12-IEs from the received segments;
2> if sl-FreqInfoList/sl-FreqInfoListSizeExt is included in SIB12-IEs:
3> if configured to receive NR sidelink communication:
4> use the resource pool(s) indicated by sl-RxPool for NR sidelink communication reception, as specified in 5.8.7;
3> if configured to transmit NR sidelink communication:
4> use the resource pool(s) indicated by sl-TxPoolSelectedNormal, or sl-TxPoolExceptional for NR sidelink communication transmission, as specified in 5.8.8;
4> perform CBR measurement on the transmission resource pool(s) indicated by sl-TxPoolSelectedNormal or sl-TxPoolExceptional for NR sidelink communication transmission, as specified in 5.5.3.1;
4> use the synchronization configuration parameters for NR sidelink communication on frequencies included in sl-FreqInfoList/sl-FreqInfoListSizeExt, as specified in 5.8.5;
3> if configured to perform SL-PRS measurement:
4> use the resource pool(s) indicated by sl-RxPool for SL-PRS measurement, as specified in 5.8.18.2;
3> if configured to transmit SL-PRS:
4> use the resource pool(s) indicated by sl-TxPoolSelectedNormal, or sl-TxPoolExceptional for SL-PRS transmission, as specified in 5.8.18.3;
4> perform CBR measurement on the transmission resource pool(s) indicated by sl-TxPoolSelectedNormal or sl-TxPoolExceptional for SL-PRS, as specified in 5.5.3.1;
4> use the synchronization configuration parameters for NR sidelink positioning on frequencies included in sl-FreqInfoList/sl-FreqInfoListSizeExt, as specified in 5.8.5;
3> if configured to receive NR sidelink discovery:
4> use the resource pool(s) indicated by sl-DiscRxPool or sl-RxPool for NR sidelink discovery reception, as specified in 5.8.13.2;
3> if configured to transmit NR sidelink discovery:
4> if the UE is configured by upper layers to transmit single hop NR sidelink L2 U2N relay discovery messages and sl-L2U2N-Relay is included in SIB12; or
4> if the UE is configured by upper layers to transmit multi hop NR sidelink L2 U2N relay discovery messages and sl-L2U2N-MH-Relay is included in SIB12; or
4> if the UE is configured by upper layers to transmit NR sidelink L3 U2N relay discovery messages and sl-L3U2N-RelayDiscovery is included in SIB12; or
4> if the UE is configured by upper layers to transmit NR sidelink non-relay discovery messages and sl-NonRelayDiscovery is included in SIB12; or
4> if the UE is configured by upper layers to transmit NR sidelink L2 U2U relay discovery messages and sl-L2-U2U-Relay is included in SIB12; or
4> if the UE is configured by upper layers to transmit NR sidelink L3 U2U relay discovery messages and sl-L3-U2U-RelayDiscovery is included in SIB12:
5> use the resource pool(s) indicated by sl-DiscTxPoolSelected, sl-TxPoolExceptional or sl-TxPoolSelectedNormal for NR sidelink discovery transmission, as specified in 5.8.13.3;
5> perform CBR measurement on the transmission resource pool(s) indicated by sl-TxPoolSelectedNormal, sl-DiscTxPoolSelected or sl-TxPoolExceptional for NR sidelink discovery transmission, as specified in 5.5.3.1;
5> use the synchronization configuration parameters for NR sidelink discovery on frequencies included in sl-FreqInfoList, as specified in 5.8.5;
2> if sl-RadioBearerConfigList or sl-RLC-BearerConfigList is included in sl-ConfigCommonNR:
3> perform sidelink DRB addition/modification/release as specified in 5.8.9.1a.1/5.8.9.1a.2;
3> if sl-RLC-BearerConfigListSizeExt is included in SIB12-IEs:
4> perform additional sidelink RLC bearer addition/modification/release as specified in 5.8.9.1a.5/5.8.9.1a.6;
2> if sl-MeasConfigCommon is included in sl-ConfigCommonNR:
3> store the NR sidelink measurement configuration;
2> if sl-DRX-ConfigCommonGC-BC is included in SIB12-IEs:
3> store the NR sidelink DRX configuration and configure lower layers to perform sidelink DRX operation for groupcast and broadcast as specified in TS 38.321 [3];
1> if the UE is acting as L2 U2N Remote UE:
2> if the sl-TimersAndConstantsRemoteUE is included in SIB12:
3> use values for timers T300, T301 and T319 as included in the sl-TimersAndConstantsRemoteUE received in SIB12;
2> else:
3> use values for timers T300, T301 and T319 as included in the ue-TimersAndConstants received in SIB1;
The UE should discard any stored segments for SIB12 if the complete SIB12 has not been assembled within a period of 3 hours. The UE shall discard any stored segments for SIB12 upon cell (re-)selection.
NOTE: The L2 U2U UE is allowed to use previous configuration based on SIB12 before receiving dedicated configuration during and immediately after state transition from idle/inactive to connected.

## 5.2.2.4.14 Actions upon reception of SIB13

Upon receiving SIB13, the UE shall perform the actions upon reception of SystemInformationBlockType21 as specified in 5.2.2.28 in TS 36.331 [10].

## 5.2.2.4.15 Actions upon reception of SIB14

Upon receiving SIB14, the UE shall perform the actions upon reception of SystemInformationBlockType26 as specified in 5.2.2.33 in TS 36.331 [10].

## 5.2.2.4.16 Actions upon reception of SIBpos

No UE requirements related to the contents of the SIBpos apply other than those specified elsewhere e.g. within TS 37.355 [49], and/or within the corresponding field descriptions.

## 5.2.2.4.17 Actions upon reception of SIB15

Upon receiving SIB15, the UE shall:
1> forward the applicable disaster roaming information for each PLMN sharing the cell to upper layers.

## 5.2.2.4.18 Actions upon reception of SIB16

Upon receiving SIB16 with cell reselection priorities for slicing, the UE shall perform the actions as specified in TS 38.304 [20].

## 5.2.2.4.19 Actions upon reception of SIB17

Upon receiving SIB17, the UE shall:
1> if the UE has stored at least one segment of SIB17 and the value tag of SIB17 has changed since a previous segment was stored:
2> discard all stored segments;
1> store the segment;
1> if all segments have been received:
2> assemble SIB17-IEs from the received segments.
The UE should discard any stored segments for SIB17 if the complete SIB17 has not been assembled within a period of 3 hours. The UE shall discard any stored segments for SIB17 upon cell (re-) selection.

## 5.2.2.4.19a Actions upon reception of SIB17bis

Upon receiving SIB17bis, the UE shall:
1> if the UE has stored at least one segment of SIB17bis and the value tag of SIB17bis has changed since a previous segment was stored:
2> discard all stored segments;
1> store the segment;
1> if all segments have been received:
2> assemble SIB17bis-IEs from the received segments.
The UE should discard any stored segments for SIB17bis if the complete SIB17bis has not been assembled within a period of 3 hours. The UE shall discard any stored segments for SIB17bis upon cell (re-) selection.

## 5.2.2.4.20 Actions upon reception of SIB18

Upon receiving SIB18, the UE shall:
1> forward the Group IDs for Network selection (GINs) in SIB18 with the corresponding SNPN identities to upper layers;

## 5.2.2.4.21 Actions upon reception of SIB19

Upon receiving SIB19 in an NTN cell, the UE in RRC_CONNECTED shall:
1> start or restart T430 for serving cell with the timer value set to ntn-UlSyncValidityDuration for the serving cell from the subframe indicated by epochTime for the serving cell.
NOTE: UE should attempt to re-acquire SIB19 before the end of the duration indicated by ntn-UlSyncValidityDuration and epochTime by UE implementation.

## 5.2.2.4.22 Actions upon reception of SIB20

No UE requirements related to the contents of SIB20 apply other than those specified elsewhere e.g. within procedures using the concerned system information, and/or within the corresponding field descriptions.

## 5.2.2.4.23 Actions upon reception of SIB21

No UE requirements related to the contents of SIB21 apply other than those specified elsewhere e.g. within procedures using the concerned system information, and/or within the corresponding field descriptions.

## 5.2.2.4.24 Actions upon reception of SIB22

No UE requirements related to the contents of SIB22 apply other than those specified elsewhere e.g. within procedures using the concerned system information, and/or within the corresponding field descriptions.

## 5.2.2.4.25 Actions upon reception of SIB23

Upon receiving SIB23, the UE shall:
1> if the UE has stored at least one segment of SIB23 and the value tag of SIB23 has changed since a previous segment was stored:
2> discard all stored segments;
1> store the segment;
1> if all segments have been received:
2> assemble SIB23-IEs from the received segments;
2> if sl-PosFreqInfoList is included in sl-PosConfigCommonNR:
3> if configured to perform SL-PRS measurement:
4> use the resource pool(s) indicated by sl-PRS-RxPool for SL-PRS measurement, as specified in 5.8.18.2;
3> if configured to transmit SL-PRS:
4> use the resource pool(s) indicated by sl-PRS-TxPoolSelectedNormal or sl-PRS-TxPoolExceptional for SL-PRS transmission, as specified in 5.8.18.3;
4> perform CBR measurement on the transmission resource pool(s) indicated by sl-PRS-TxPoolSelectedNormal or sl-PRS-TxPoolExceptional for SL-PRS transmission, as specified in 5.5.3.1;
4> use the synchronization configuration parameters for NR sidelink positioning on frequencies included in sl-PosFreqInfoList, as specified in 5.8.5;
The UE should discard any stored segments for SIB23 if the complete SIB23 has not been assembled within a period of 3 hours. The UE shall discard any stored segments for SIB23 upon cell (re-)selection.

## 5.2.2.4.26 Actions upon reception of SIB24

No UE requirements related to the contents of SIB24 apply other than those specified elsewhere e.g., within procedures using the concerned system information, and/or within the corresponding field descriptions.

## 5.2.2.4.27 Actions upon reception of SIB25

No UE requirements related to the contents of SIB25 apply other than those specified elsewhere e.g. within procedures using the concerned system information, and/or within the corresponding field descriptions.

## 5.2.2.4.28 Actions upon reception of SIB26

Upon receiving SIB26, the UE shall:
1> store the SIB26;
1> consider the stored SIB26 is valid for acquiring OD-SIB1 of this cell in accordance with clause 5.2.2.3.1;
1> consider the stored SIB26 is valid for cell indicated in validSIB26-Cells for acquiring OD-SIB1 during (re)selection to that cell, and after (re)selection to that cell if the stored SIB26 is a valid version for that cell in accordance with clause 5.2.2.2.1.

## 5.2.2.4.29 Actions upon reception of SIB27

No UE requirements related to the contents of SIB27 apply other than those specified elsewhere e.g. within procedures using the concerned system information, and/or within the corresponding field descriptions.

## 5.2.2.4.30 Actions upon reception of SIB28

No UE requirements related to the contents of SIB28 apply other than those specified elsewhere e.g. within procedures using the concerned system information, and/or within the corresponding field descriptions.

