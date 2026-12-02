# TS 38.331 v19.3.0 — 5.3.5.5 Cell Group configuration

## 5 Procedures



## 5.3 Connection control



## 5.3.5 RRC reconfiguration



## 5.3.5.1 General

Figure 5.3.5.1-1: RRC reconfiguration, successful
Figure 5.3.5.1-2: RRC reconfiguration, failure
The purpose of this procedure is to modify an RRC connection, e.g. to establish/modify/release RBs/BH RLC channels/Uu Relay RLC channels/PC5 Relay RLC channels, to perform reconfiguration with sync, to setup/modify/release measurements, to add/modify/release SCells and cell groups, to add/modify/release conditional reconfiguration configuration, to add/modify/release LTM configuration, and to add/modify/release MP configuration. As part of the procedure, NAS dedicated information may be transferred from the Network to the UE.
RRC reconfiguration to perform reconfiguration with sync includes, but is not limited to, the following cases:
- reconfiguration with sync and security key refresh, involving RA to the PCell/PSCell, MAC reset, refresh of security and re-establishment of RLC and PDCP triggered by explicit indicators;
- reconfiguration with sync but without security key refresh, involving RA to the PCell/PSCell, MAC reset and RLC re-establishment and PDCP data recovery (for AM DRB or AM MRB) triggered by explicit indicators;
- reconfiguration with sync for DAPS and security key refresh, involving RA to the target PCell, establishment of target MAC, and
- for non-DAPS bearer: refresh of security and re-establishment of RLC and PDCP triggered by explicit indicators;
- for DAPS bearer: establishment of RLC for the target PCell, refresh of security and reconfiguration of PDCP to add the ciphering function, the integrity protection function and ROHC function of the target PCell;
- for SRB: refresh of security and establishment of RLC and PDCP for the target PCell;
- reconfiguration with sync for DAPS but without security key refresh, involving RA to the target PCell, establishment of target MAC, and
- for non-DAPS bearer: RLC re-establishment and PDCP data recovery (for AM DRB or AM MRB) triggered by explicit indicators.
- for DAPS bearer: establishment of RLC for target PCell, reconfiguration of PDCP to add the ciphering function, the integrity protection function and ROHC function of the target PCell;
- for SRB: establishment of RLC and PDCP for the target PCell.
- reconfiguration with sync for direct-to-indirect path switch or indirect-to-indirect path switch, not involving RA at target side, involving re-establishment of PDCP /PDCP data recovery (for AM DRB) triggered by explicit indicators;
- reconfiguration with sync for LTM cell switch, and
- depending on a network indication, involving or not involving security key refresh;
- involving or not involving RA to the target LTM candidate SpCell according to a network indication;
- MAC reset;
- depending on a network indication, involving or not involving re-establishment of RLC and PDCP data recovery (for AM DRB), or re-establishment/release of RLC and re-establishment of PDCP.
In (NG)EN-DC and NR-DC, SRB3 can be used for measurement configuration and reporting, for UE assistance (re-)configuration and reporting for power savings, for IP address (re-)configuration and reporting for IAB-nodes, to (re-)configure MAC, RLC, BAP, physical layer and RLF timers and constants of the SCG configuration, to reconfigure PDCP for DRBs associated with the S-KgNB or SRB3, to reconfigure SDAP for DRBs associated with S-KgNB in NGEN-DC and NR-DC, to add/modify/release conditional PSCell change configuration or subsequent CPAC configuration, and to add/modify/release the LTM configuration associated with the SCG (only in NR-DC), provided that the (re-)configuration does not require any MN involvement, and to transmit RRC messages between the MN and the UE during fast MCG link recovery. In (NG)EN-DC and NR-DC, only measConfig, radioBearerConfig, conditionalReconfiguration, ltm-Config (only in NR-DC), bap-Config, iab-IP-AddressConfigurationList, otherConfig, appLayerMeasConfig and/or secondaryCellGroup are included in RRCReconfiguration received via SRB3, except when RRCReconfiguration is received within DLInformationTransferMRDC.
When a clause of 5.3.5 is executed due to an LTM cell switch execution (i.e., as specified in 5.3.5.18.6) or due to a conditional reconfiguration execution for subsequent CPAC (i.e., as specified in 5.3.5.13.8), every appearance of "the received" before RRCReconfiguration message, before a field name, or before an IE name, refers to the RRCReconfiguration message that the UE applies, as specified in 5.3.5.18.6, 5.3.5.13.8, or the field or IE in that RRCReconfiguration message.

## 5.3.5.5 Cell Group configuration



## 5.3.5.5.1 General

The network configures the UE with Master Cell Group (MCG), and zero or one Secondary Cell Group (SCG). In (NG)EN-DC, the MCG is configured as specified in TS 36.331 [10], and for NE-DC, the SCG is configured as specified in TS 36.331 [10]. The network provides the configuration parameters for a cell group in the CellGroupConfig IE.
The UE performs the following actions based on a received CellGroupConfig IE:
1> if the CellGroupConfig contains the spCellConfig with reconfigurationWithSync:
2> perform Reconfiguration with sync according to 5.3.5.5.2;
2> resume all suspended radio bearers except the SRBs for the source cell group, and resume SCG transmission for all radio bearers, and resume BH RLC channels and resume SCG transmission for BH RLC channels for IAB-MT, if suspended;
NOTE 1: If the SCG is deactivated, resuming SCG transmission for all radio bearers does not imply that PDCP PDUs can be transmitted or received on SCG RLC bearers.
1> if the CellGroupConfig contains the rlc-BearerToReleaseList or rlc-BearerToReleaseListExt:
2> perform RLC bearer release as specified in 5.3.5.5.3;
1> if the CellGroupConfig contains the rlc-BearerToAddModList:
2> perform the RLC bearer addition/modification as specified in 5.3.5.5.4;
1> if the CellGroupConfig contains the mac-CellGroupConfig:
2> configure the MAC entity of this cell group as specified in 5.3.5.5.5;
1> if the CellGroupConfig contains the sCellToReleaseList:
2> perform SCell release as specified in 5.3.5.5.8;
1> if the CellGroupConfig contains the spCellConfig:
2> configure the SpCell as specified in 5.3.5.5.7;
1> if the CellGroupConfig contains the sCellToAddModList:
2> perform SCell addition/modification as specified in 5.3.5.5.9;
1> if the CellGroupConfig contains the bh-RLC-ChannelToReleaseList:
2> perform BH RLC channel release as specified in 5.3.5.5.10;
1> if the CellGroupConfig contains the bh-RLC-ChannelToAddModList:
2> perform the BH RLC channel addition/modification as specified in 5.3.5.5.11;
1> if the CellGroupConfig contains the uu-RelayRLC-ChannelToReleaseList:
2> perform Uu Relay RLC channel release as specified in 5.3.5.5.12;
1> if the CellGroupConfig contains the uu-RelayRLC-ChannelToAddModList:
2> perform the Uu Relay RLC channel addition/modification as specified in 5.3.5.5.13;
1> if the CellGroupConfig contains the ncr-FwdConfig:
2> perform the NCR-Fwd configuration as specified in 5.3.5.5.14;
1> if the CellGroupConfig contains the autonomousDenialParameters:
2> consider itself to be allowed to deny any transmission in a particular UL slot if during the number of slots indicated by autonomousDenialValidity, preceding and including this particular slot, it autonomously denied fewer UL slots than indicated by autonomousDenialSlots within the same cell group;
NOTE 2: When counting the number of denied UL slots, the UE sums up the denied UL slots across all serving cells within the same cell group. When counting the number of slots indicated by autonomousDenialValidity, the UE sums up the UL slots across all serving cells within the same cell group.
NOTE 3: When multiple denied UL slots across all serving cells partially or fully overlap in the time domain, the number of denied UL slots across all serving cells is counted as one denied UL slot, based on the longest slot.

## 5.3.5.5.2 Reconfiguration with sync

The UE shall perform the following actions to execute a reconfiguration with sync.
1> if the AS security is not activated, perform the actions upon going to RRC_IDLE as specified in 5.3.11 with the release cause 'other' upon which the procedure ends;
1> stop timer T430 if running;
1> if no DAPS bearer is configured:
2> stop timer T310 for the corresponding SpCell, if running;
1> if this procedure is executed for the MCG:
2> if timer T316 is running;
3> stop timer T316;
3> if the UE supports RLF-Report for fast MCG recovery procedure as specified in TS 38.306 [26]:
4> set the elapsedTimeT316 in the VarRLF-Report to the value of the elapsed time of the timer T316;
4> set the pSCellId in the VarRLF-Report to the global cell identity of the PSCell, if available, otherwise to the physical cell identity and carrier frequency of the PSCell;
3> else:
4> clear the information included in VarRLF-Report, if any;
2> resume MCG transmission, if suspended.
1> stop timer T312 for the corresponding SpCell, if running;
1> if sl-PathSwitchConfig is included:
2> apply the value of the newUE-Identity as the C-RNTI;
2> if sl-IndirectPathMaintain is not included in reconfigurationWithSync:
3> if the UE is L2 U2N remote UE at source side:
4> indicate to upper layer to trigger PC5 unicast link release with the source L2 U2N Relay UE;
3> consider the target L2 U2N Relay UE to be the one indicated by the targetRelayUE-Identity in the sl-PathSwitchConfig;
3> start timer T420 for the corresponding target L2 U2N Relay UE with the timer value set to t420, as included in the sl-PathSwitchConfig;
3> indicate to upper layer (to trigger the PC5 unicast link establishment) with the target L2 U2N Relay UE indicated by the targetRelayUE-Identity;
3> apply the default configuration of SL-RLC1 as defined in 9.2.4 for SRB1;
2> else:
3> consider the connected L2 U2N Relay UE on the indirect path as the target L2 U2N relay UE, and maintain the PC5 connection with the L2 U2N Relay UE;
1> else (sl-PathSwitchConfig is not included):
2> if this procedure is executed for the MCG or if this procedure is executed for an SCG not indicated as deactivated in the E-UTRA or NR RRC message in which the RRCReconfiguration message is embedded:
3> start timer T304 for the corresponding SpCell with the timer value set to t304, as included in the reconfigurationWithSync;
2> if the frequencyInfoDL is included:
3> consider the target SpCell to be one on the SSB frequency indicated by the frequencyInfoDL with a physical cell identity indicated by the physCellId;
2> else:
3> consider the target SpCell to be one on the SSB frequency of the source SpCell with a physical cell identity indicated by the physCellId;
2> if this procedure is performed due to an LTM cell switch execution:
3> perform LTM cell switch execution conditions modification as specified in 5.3.5.18.1a;
3> start synchronising to the DL of the indicated LTM candidate cell, if no DL synchronization for the indicated LTM candidate cell has been already acquired;
2> else:
3> if the target SpCell is different from current SpCell:
4> if VarLTM-ExecutionConditionList is not empty:
5> perform LTM cell switch execution conditions modification as specified in 5.3.5.18.1a;
3> start synchronising to the DL of the target SpCell;
2> apply the specified BCCH configuration defined in 9.1.1.1 for the target SpCell;
2> acquire the MIB of the target SpCell, which is scheduled as specified in TS 38.213 [13];
2> if NTN-Config is configured for the target cell:
3> start timer T430 with the timer value set to ntn-UlSyncValidityDuration from the subframe indicated by epochTime, according to the target cell NTN-Config;
NOTE 1: The UE should perform the reconfiguration with sync as soon as possible following the reception of the RRC message triggering the reconfiguration with sync, which could be before confirming successful reception (HARQ and ARQ) of this message.
NOTE 2: The UE may omit reading the MIB if the UE already has the required timing information, or the timing information is not needed for random access, or if not needed for RACH-less initial UL transmission.
NOTE 2a: A UE with DAPS bearer does not monitor for system information updates in the source PCell.
2> If any DAPS bearer is configured:
3> create a MAC entity for the target cell group with the same configuration as the MAC entity for the source cell group;
3> for each DAPS bearer:
4> establish an RLC entity or entities for the target cell group, with the same configurations as for the source cell group;
4> establish the logical channel for the target cell group, with the same configurations as for the source cell group;
NOTE 2b: In order to understand if a DAPS bearer is configured, the UE needs to check the presence of the field daps-Config within the RadioBearerConfig IE received in radioBearerConfig or radioBearerConfig2.
3> for each SRB:
4> establish an RLC entity for the target cell group, with the same configurations as for the source cell group;
4> establish the logical channel for the target cell group, with the same configurations as for the source cell group;
3> suspend SRBs for the source cell group;
NOTE 3: Void
3> apply the value of the newUE-Identity as the C-RNTI in the target cell group;
3> configure lower layers for the target SpCell in accordance with the received spCellConfigCommon;
3> configure lower layers for the target SpCell in accordance with any additional fields, not covered in the previous, if included in the received reconfigurationWithSync.
2> else:
3> reset the MAC entity of this cell group;
3> consider the SCell(s) of this cell group, if configured, that are not included in the SCellToAddModList in the RRCReconfiguration message, to be in deactivated state;
3> apply the value of the newUE-Identity as the C-RNTI for this cell group;
3> configure lower layers in accordance with the received spCellConfigCommon;
3> if rach-LessHO is included:
4> configure lower layers in accordance with rach-LessHO for the target SpCell;
3> configure lower layers in accordance with any additional fields, not covered in the previous, if included in the received reconfigurationWithSync.
2> if the UE is acting as L2 U2N Remote UE at the source side:
3> if the sl-IndirectPathMaintain is not included in reconfigurationWithSync:
4> indicate upper layer to trigger PC5 unicast link release.
Upon L2 U2N Relay UE receiving reconfigurationWithSync, it either indicates to upper layers (to trigger PC5 unicast link release with the connected L2 U2N Remote UE(s) or with its child UE(s)) or sends NotificationMessageSidelink message to the connected L2 U2N Remote UE(s) or to the child UE(s) in accordance with 5.8.9.10.
NOTE 4: The MP direct path release is realized by direct-to-indirect path switch procedure (i.e. sl-PathSwitchConfig and sl-indirectPathMaintain included in RRCReconfiguration message), where MP is configured in source side.

## 5.3.5.5.3 RLC bearer release

The UE shall:
1> for each logicalChannelIdentity/LogicalChannelIdentityExt value included in the rlc-BearerToReleaseList/rlc-BearerToReleaseListExt that is part of the current UE configuration within the same cell group (LCH release); or
1> for each logicalChannelIdentity value that is to be released as the result of an SCG release according to 5.3.5.4; or
1> for each logicalChannelIdentity value that is to be released as the result of LTM cell switch execution according to 5.3.5.18.6:
2> release the RLC entity or entities as specified in TS 38.322 [4], clause 5.1.3;
2> release the corresponding logical channel.

## 5.3.5.5.4 RLC bearer addition/modification

For each RLC-BearerConfig received in the rlc-BearerToAddModList IE the UE shall:
1> if the UE's current configuration contains an RLC bearer with the received logicalChannelIdentity/LogicalChannelIdentityExt within the same cell group:
2> if the RLC bearer is associated with an DAPS bearer, or
2> if any DAPS bearer is configured and the RLC bearer is associated with an SRB:
3> reconfigure the RLC entity or entities for the target cell group in accordance with the received rlc-Config;
3> reconfigure the logical channel for the target cell group in accordance with the received mac-LogicalChannelConfig;
2> else:
3> if reestablishRLC is received:
4> re-establish the RLC entity as specified in TS 38.322 [4];
3> reconfigure the RLC entity or entities in accordance with the received rlc-Config;
3> reconfigure the logical channel in accordance with the received mac-LogicalChannelConfig;
3> if servedMBS-RadioBearer is received:
4> associate this logical channel with the PDCP entity identified by servedMBS-RadioBearer;
NOTE 1: For DRB and SRB, the network does not re-associate an already configured logical channel with another radio bearer. Hence, servedRadioBearer is not present in this case. For MRB, the network does not re-associate an already configured logical channel with DRB or SRB or another MRB (i.e. MRB with another PDCP entity). Hence multicastRLC-BearerConfig is not present in this case. If a radio bearer is released and another is added with the same radio bearer identity, it is considered as a new (different) radio bearer. Hence, the network also releases the RLC bearer(s) associated with the released radio bearer.
NOTE 2: In DAPS handover, the UE may perform RLC entity re-establishment (if reestablishRLC is set) for an RLC bearer associated with a non-DAPS bearer when indication of successful completion of random access towards target cell is received from lower layers as specified in TS 38.321 [3].
1> else (a logical channel with the given logicalChannelIdentity/LogicalChannelIdentityExt is not configured within the same cell group, including the case when full configuration option is used):
2> if the servedRadioBearer associates the logical channel with an SRB and rlc-Config is not included:
3> establish an RLC entity in accordance with the default configuration defined in 9.2 for the corresponding SRB;
2> else:
3> establish an RLC entity in accordance with the received rlc-Config;
2> if the servedRadioBearer associates the logical channel with an SRB and if mac-LogicalChannelConfig is not included:
3> configure this MAC entity with a logical channel in accordance to the default configuration defined in 9.2 for the corresponding SRB;
2> else:
3> configure this MAC entity with a logical channel in accordance to the received mac-LogicalChannelConfig;
2> associate this logical channel with the PDCP entity identified by servedRadioBearer or servedMBS-RadioBearer.

## 5.3.5.5.5 MAC entity configuration

The UE shall:
1> if SCG MAC is not part of the current UE configuration (i.e. SCG establishment):
2> create an SCG MAC entity;
1> if any DAPS bearer is configured:
2> reconfigure the MAC main configuration for the target cell group in accordance with the received mac-CellGroupConfig excluding tag-ToReleaseList and tag-ToAddModList;
1> else:
2> reconfigure the MAC main configuration of the cell group in accordance with the received mac-CellGroupConfig excluding tag-ToReleaseList and tag-ToAddModList;
1> if the received mac-CellGroupConfig includes the tag-ToReleaseList:
2> for each TAG-Id value included in the tag-ToReleaseList that is part of the current UE configuration:
3> release the TAG indicated by TAG-Id;
1> if the received mac-CellGroupConfig includes the tag-ToAddModList:
2> for each tag-Id value included in tag-ToAddModList that is not part of the current UE configuration (TAG addition):
3> add the TAG, corresponding to the tag-Id, in accordance with the received timeAlignmentTimer;
2> for each tag-Id value included in tag-ToAddModList that is part of the current UE configuration (TAG modification):
3> reconfigure the TAG, corresponding to the tag-Id, in accordance with the received timeAlignmentTimer.

## 5.3.5.5.6 RLF Timers & Constants configuration

The UE shall:
1> if the received rlf-TimersAndConstants is set to release:
2> if any DAPS bearer is configured:
3> use values for timers T301, T310, T311 and constants N310, N311 for the target cell group, as included in ue-TimersAndConstants received in SIB1;
2> else:
3> use values for timers T301, T310, T311 and constants N310, N311, as included in ue-TimersAndConstants received in SIB1;
1> else:
2> if any DAPS bearer is configured:
3> configure the value of timers and constants for the target cell group in accordance with received rlf-TimersAndConstants;
2> else:
3> (re-)configure the value of timers and constants in accordance with received rlf-TimersAndConstants;
3> stop timer T310 for this cell group, if running;
3> stop timer T312 for this cell group, if running;
3> reset the counters N310 and N311.

## 5.3.5.5.7 SpCell Configuration

The UE shall:
1> if the UE is acting as L2 U2N Remote UE and is not configured with MP:
2> if the SpCellConfig contains the rlf-TimersAndConstants which is set to setup:
3> use value for timers T311 as received in rlf-TimersAndConstants;
2> else if rlf-TimersAndConstants is not configured for this cell group or SpCellConfig contains the rlf-TimersAndConstants which is set to release:
3> use value for timers T311, as included in ue-TimersAndConstants received in SIB1;
1> else
2> if the SpCellConfig contains the rlf-TimersAndConstants:
3> configure the RLF timers and constants for this cell group as specified in 5.3.5.5.6;
2> else if rlf-TimersAndConstants is not configured for this cell group:
3> if any DAPS bearer is configured:
4> use values for timers T301, T310, T311 and constants N310, N311 for the target cell group, as included in ue-TimersAndConstants received in SIB1;
3> else
4> use values for timers T301, T310, T311 and constants N310, N311, as included in ue-TimersAndConstants received in SIB1;
2> if the SpCellConfig contains spCellConfigDedicated:
3> configure the SpCell in accordance with the spCellConfigDedicated;
NOTE: CSI report configurations including reportConfigType set to periodic and configurationForBM-PredictionAndDataCollection with reportQuantity-r19 set to p-CRI or p-SSB-Index or p-CRI-RSRP or p-SSB-Index-RSRP are submitted to lower layers only if they are applicable and included in the RRCReconfiguration message or RRCResume message that invoked the procedure.
3> consider the bandwidth part indicated in firstActiveUplinkBWP-Id, if included in the spCellConfigDedicated, to be the active uplink bandwidth part;
3> if the firstActiveDownlinkBWP-Id is included in the spCellConfigDedicated:
4> if the SpCellConfig is included in an RRCReconfiguration message contained in an NR or E-UTRA RRC message indicating that the SCG is deactivated:
5> consider the bandwidth part indicated in firstActiveDownlinkBWP-Id to be the bandwidth part for Radio Link Monitoring, Beam Failure Detection and measurements;
4> else:
5> consider the bandwith part indicated in firstActiveDownlinkBWP-Id to be the active downlink bandwidth part;
3> if csi-LoggedMeasurementConfigToAddModList is included within csi-MeasConfig in spCellConfigDedicated:
4> perform logging of measurements for network-side data collection as specified in 5.5c;
3> if any of the reference signal(s) that are used for radio link monitoring are reconfigured by the received spCellConfigDedicated:
4> stop timer T310 for the corresponding SpCell, if running;
4> stop timer T312 for the corresponding SpCell, if running;
4> reset the counters N310 and N311.
1> if the SpCellConfig contains the lowMobilityEvaluationConnected:
2> the UE may perform the evaluation of the low mobility criterion for this cell group as specified in 5.7.13.1;
1> if the SpCellConfig contains the goodServingCellEvaluationRLM:
2> the UE may perform the evaluation of the good serving cell quality criterion for this SpCell as specified in 5.7.13.2;
1> if the SpCellConfig contains the goodServingCellEvaluationBFD:
2> the UE may perform the evaluation of the good serving cell quality criterion for this serving cell as specified in 5.7.13.2;

## 5.3.5.5.8 SCell Release

The UE shall:
1> if the release is triggered by reception of the sCellToReleaseList:
2> for each sCellIndex value included in the sCellToReleaseList:
3> if the current UE configuration includes an SCell with value sCellIndex:
4> release the SCell.

## 5.3.5.5.9 SCell Addition/Modification

The UE shall:
1> for each sCellIndex value included in the sCellToAddModList that is not part of the current UE configuration (SCell addition):
2> add the SCell, corresponding to the sCellIndex, in accordance with the sCellConfigCommon and sCellConfigDedicated;
NOTE1: CSI report configurations including reportConfigType set to periodic and configurationForBM-PredictionAndDataCollection with reportQuantity-r19 set to p-CRI or p-SSB-Index or p-CRI-RSRP or p-SSB-Index-RSRP are submitted to lower layers only if they are applicable and included in the RRCReconfiguration message or RRCResume message that invoked the procedure.
2> if the sCellState is included:
3> configure lower layers to consider the SCell to be in activated state;
2> else:
3> configure lower layers to consider the SCell to be in deactivated state;
2> for each measId included in the measIdList within VarMeasConfig:
3> if SCells are not applicable for the associated measurement; and
3> if the concerned SCell is included in cellsTriggeredList defined within the VarMeasReportList for this measId:
4> remove the concerned SCell from cellsTriggeredList defined within the VarMeasReportList for this measId;
2> if the SCellConfig contains the goodServingCellEvaluationBFD:
3> the UE may perform the evaluation of the good serving cell quality criterion for this serving cell as specified in 5.7.13.2;
2> if csi-LoggedMeasurementConfigToAddModList is included within csi-MeasConfig in sCellConfigDedicated:
3> perform logging of measurements for network-side data collection as specified in 5.5c.
1> for each sCellIndex value included in the sCellToAddModList that is part of the current UE configuration (SCell modification):
2> modify the SCell configuration in accordance with the sCellConfigDedicated;
NOTE 2: CSI report configurations including reportConfigType set to periodic and configurationForBM-PredictionAndDataCollection with reportQuantity-r19 set to p-CRI or p-SSB-Index or p-CRI-RSRP or p-SSB-Index-RSRP are submitted to lower layers only if they are applicable and included in the RRCReconfiguration message or RRCResume message that invoked the procedure.
2> if the sCellToAddModList was received in an RRCReconfiguration message including reconfigurationWithSync, or received in an RRCResume message, or received in an RRCReconfiguration message including reconfigurationWithSync embedded in an RRCResume message or embedded in an RRCReconfiguration message or embedded in an E-UTRA RRCConnectionReconfiguration message or embedded in an E-UTRA RRCConnectionResume message, or received in an RRCReconfiguration message embedded in an RRCReconfiguration message or embedded in an E-UTRA RRCConnectionReconfiguration message activating deactivated SCG:
3> if the sCellState is included:
4> configure lower layers to consider the SCell to be in activated state;
3> else:
4> configure lower layers to consider the SCell to be in deactivated state.
2> if the SCellConfig contains the goodServingCellEvaluationBFD:
3> the UE may perform the evaluation of the good serving cell quality criterion for this serving cell as specified in 5.7.13.2;
2> if csi-LoggedMeasurementConfigToAddModList is included within csi-MeasConfig in sCellConfigDedicated:
3> perform logging of measurements for network-side data collection as specified in 5.5c.

## 5.3.5.5.10 BH RLC channel release

The IAB-node shall:
1> for each BH-RLC-ChannelID value included in the bh-RLC-ChannelToReleaseList that is part of the current IAB-node configuration within the same cell group (LCH release); or
1> for each BH-RLC-ChannelID value that is to be released as the result of an SCG release according to 5.3.5.4:
2> release the RLC entity or entities as specified in TS 38.322 [4], clause 5.1.3;
2> release the corresponding logical channel.

## 5.3.5.5.11 BH RLC channel addition/modification

For each BH-RLC-ChannelConfig received in the bh-RLC-ChannelToAddModList IE the IAB-node shall:
1> if the current configuration contains a BH RLC Channel with the received bh-RLC-ChannelID within the same cell group:
2> if reestablishRLC is received:
3> re-establish the RLC entity as specified in TS 38.322 [4];
2> reconfigure the RLC entity or entities in accordance with the received rlc-Config;
2> reconfigure the logical channel in accordance with the received mac-LogicalChannelConfig;
1> else (a backhaul logical channel with the given BH-RLC-ChannelID was not configured before within the same cell group):
2> establish an RLC entity in accordance with the received rlc-Config;
2> configure this MAC entity with a logical channel in accordance to the received mac-LogicalChannelConfig.

## 5.3.5.5.12 Uu Relay RLC channel release

The L2 U2N Relay UE in case of single hop or L2 Last U2N Relay UE or N3C relay UE shall:
1> for each Uu-RelayRLC-ChannelID value included in the uu-RelayRLC-ChannelToReleaseList that is part of the current configuration within the same cell group (LCH release):
2> release the RLC entity as specified in TS 38.322 [4], clause 5.1.3;
2> release the corresponding logical channel.

## 5.3.5.5.13 Uu Relay RLC channel addition/modification

For each Uu-RelayRLC-ChannelConfig received in the uu-RelayRLC-ChannelToAddModList the L2 U2N Relay UE in case of single hop or L2 Last U2N Relay UE or N3C relay UE shall:
1> if the current configuration contains a Uu Relay RLC channel with the same uu-RelayRLC-ChannelID within the same cell group:
2> if reestablishRLC is received:
3> re-establish the RLC entity as specified in TS 38.322 [4];
2> reconfigure the RLC entity in accordance with the received rlc-Config;
2> reconfigure the logical channel in accordance with the received mac-LogicalChannelConfig;
1> else (a logical channel with the given uu-RelayRLC-ChannelID was not configured before within the same cell group):
2> establish an RLC entity in accordance with the received rlc-Config;
2> configure this MAC entity with a logical channel in accordance to the received mac-LogicalChannelConfig.

## 5.3.5.5.14 NCR-Fwd configuration

The NCR-MT shall:
1> if ncr-FwdConfig is set to setup:
2> if ncr-FwdConfig includes periodic forwarding resource configuration:
3> indicate to NCR-Fwd to forward in accordance with the configured periodic forwarding resource set(s);
1> else (ncr-FwdConfig is set to release):
2> release ncr-FwdConfig;
2> indicate to NCR-Fwd to cease forwarding.

