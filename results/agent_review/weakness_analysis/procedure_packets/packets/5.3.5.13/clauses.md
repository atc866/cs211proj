# TS 38.331 v19.3.0 — 5.3.5.13 Conditional Reconfiguration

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

## 5.3.5.13 Conditional Reconfiguration



## 5.3.5.13.1 General

The network configures the UE with one or more candidate target SpCells in the conditional reconfiguration. The UE evaluates the condition of each configured candidate target SpCell. The UE applies the conditional reconfiguration associated with one of the target SpCells which fulfils associated execution condition.
The network can also configure the UE with one or more candidate target PCells associated with one or more candidate target PSCells. The UE evaluates the conditions for the candidate target PCells and the associated candidate target PSCells in parallel and applies a target configuration that include PCell and PSCell for which the associated execution conditions are fulfilled. If there are multiple candidate PSCells associated with one candidate target PCell, the network provides multiple conditional configurations for the same candidate target PCell, i.e., each configuration contains one MCG configuration (for the same candidate target PCell) and one SCG configuration (for one of the multiple associated candidate PSCells). For this case, the network may also provide a complementary CHO only configuration, i.e., there is execution condition only for candidate PCell.
The network provides the configuration parameters for the target SpCell(s) in the condRRCReconfig.
In NR-DC, the UE may receive two independent conditionalReconfiguration:
- a conditionalReconfiguration associated with MCG, that is included in the RRCReconfiguration message received via SRB1; and
- a conditionalReconfiguration, associated with SCG, that is included in the RRCReconfiguration message received via SRB3, or, alternatively, included within a RRCReconfiguration message embedded in a RRCReconfiguration message received via SRB1.
In this case:
- the UE maintains two independent VarConditionalReconfig, one associated with each conditionalReconfiguration;
- the UE independently performs all the procedures in clause 5.3.5.13 for each conditionalReconfiguration and the associated VarConditionalReconfig, unless explicitly stated otherwise;
- the UE performs the procedures in clause 5.5 for the VarConditionalReconfig associated with the same cell group like the measConfig.
In EN-DC, the VarConditionalReconfig is associated with the SCG.
In NE-DC and when no SCG is configured, the VarConditionalReconfig is associated with the MCG.
The UE performs the following actions based on a received ConditionalReconfiguration IE:
1> if the ConditionalReconfiguration contains the condReconfigToRemoveList:
2> perform conditional reconfiguration removal procedure as specified in 5.3.5.13.2;
1> if the ConditionalReconfiguration contains the condReconfigToAddModList:
2> perform conditional reconfiguration addition/modification as specified in 5.3.5.13.3;
1> if the ConditionalReconfiguration contains the scpac-ReferenceConfiguration:
2> perform subsequent CPAC reference configuration addition/removal as specified in 5.3.5.13.6;
1> if the ConditionalReconfiguration contains the sk-CounterConfiguration:
2> perform sk-CounterList addition/modification/removal as specified in 5.3.5.13.7;
1> if the ConditionalReconfiguration contains the servingSecurityCellSetId:
2> if the current VarServingSecurityCellSetID includes servingSecurityCellSetId:
3> replace the servingSecurityCellSetId value within VarServingSecurityCellSetID with the received servingSecurityCellSetID;
2> else:
3> store the received servingSecurityCellSetId within VarServingSecurityCellSetID.

## 5.3.5.13.2 Conditional reconfiguration removal

The UE shall:
1> for each condReconfigId value included in the condReconfigToRemoveList that is part of the current UE conditional reconfiguration in VarConditionalReconfig:
2> remove the entry with the matching condReconfigId from the VarConditionalReconfig;
NOTE 1: The UE does not consider the message as erroneous if the condReconfigToRemoveList includes any condReconfigId value that is not part of the current UE configuration.
NOTE 2: Void.

## 5.3.5.13.3 Conditional reconfiguration addition/modification

For each condReconfigId received in the condReconfigToAddModList IE the UE shall:
1> if an entry with the matching condReconfigId exists in the condReconfigToAddModList within the VarConditionalReconfig:
2> if the entry in condReconfigToAddModList includes an condExecutionCond, condExecutionCondSCG, or condExecutionCondPSCell;
3> replace condExecutionCond, condExecutionCondSCG, or condExecutionCondPSCell within the VarConditionalReconfig with the value received for this condReconfigId;
2> if the entry in condReconfigToAddModList includes subsequentCondReconfig containing condExecutionCondToAddModList:
3> for each condReconfigId received in condExecutionCondToAddModList:
4> if an entry with the matching condReconfigId exists in the condExecutionCondToAddModList within VarConditionalReconfig;
5> replace the entry in condExecutionCondToAddModList within VarConditionalReconfig with the value received for this condReconfigId;
4> else:
5> add a new entry in condExecutionCondToAddModList within VarConditionalReconfig with the value received for this condReconfigId;
2> if the entry in condReconfigToAddModList includes subsequentCondReconfig containing condExecutionCondToReleaseList:
3> for each condReconfigId received in condExecutionCondToReleaseList that is part of current stored condExecutionCondToAddModList within VarConditionalReconfig:
4> remove the entry in condExecutionCondToAddModList within VarConditionalReconfig with the value received for this condReconfigId;
NOTE 1: The UE does not consider the message as erroneous if the condExecutionCondToReleaseList includes any condReconfigId value that is not part of the current UE configuration.
2> if the entry in condReconfigToAddModList includes a securityCellSetId;
3> replace securityCellSetId within the VarConditionalReconfig with the value received for this condReconfigId;
NOTE 2: The UE should release the entry within VarServingSecurityCellSetID in case all the subsequent CPAC configurations are released.
2> if the entry in condReconfigToAddModList includes a condRRCReconfig;
3> replace condRRCReconfig within the VarConditionalReconfig with the value received for this condReconfigId;
1> else:
2> add a new entry for this condReconfigId within the VarConditionalReconfig;
1> perform conditional reconfiguration evaluation as specified in 5.3.5.13.4;

## 5.3.5.13.4 Conditional reconfiguration evaluation

The UE shall:
1> for each condReconfigId within the VarConditionalReconfig:
2> if the RRCReconfiguration within condRRCReconfig includes the masterCellGroup including the reconfigurationWithSync:
3> if the associated condExecutionCondPSCell is configured:
4> consider the cell which has a physical cell identity matching the value indicated in the ServingCellConfigCommon included in the reconfigurationWithSync within the masterCellGroup in the received condRRCReconfig to be applicable cell; and
4> consider the cell which has a physical cell identity matching the value indicated in the ServingCellConfigCommon included in the reconfigurationWithSync within the secondaryCellGroup within the nr-SCG within the received condRRCReconfig to be applicable cell;
3> else:
4> consider the cell which has a physical cell identity matching the value indicated in the ServingCellConfigCommon included in the reconfigurationWithSync within the masterCellGroup in the received condRRCReconfig to be applicable cell;
2> else if the RRCReconfiguration within condRRCReconfig includes the secondaryCellGroup including the reconfigurationWithSync:
3> if the cell which has a physical cell identity matching the value indicated in the ServingCellConfigCommon included in the reconfigurationWithSync within the secondaryCellGroup within the received condRRCReconfig is not the PSCell:
4> if subsequentCondReconfig is not included for the condReconfigId; or
4> if subsequentCondReconfig is not included for the PSCell; or
4> if subsequentCondReconfig is included for the condReconfigId and there is a subsequentCondReconfig for the PSCell with a matching condReconfigId value in condExecutionCondToAddModList:
5> consider the cell to be applicable cell;
NOTE 0: For CHO configured with only condEventD1, condEventD2 or condEventT1 (without any RRM measurement event), it is up to UE implementation whether and how to detect the applicable cell.
2> if condExecutionCondSCG is configured:
3> in the remainder of the procedure, consider each measId indicated in the condExecutionCondSCG as a measId in the VarMeasConfig associated with the SCG measConfig;
2> if the condExecutionCondPSCell is configured:
3> in the remainder of the procedure, consider each measId indicated in the condExecutionCondPSCell as a measId in the VarMeasConfig associated with the MCG measConfig;
2> if condExecutionCond is configured:
3> if it is configured via SRB3 or configured within nr-SCG or within nr-SecondaryCellGroupConfig (specified in TS 36.331[10]) via SRB1:
4> in the remainder of the procedure, consider each measId indicated in the condExecutionCond as a measId in the VarMeasConfig associated with the SCG measConfig;
3> else:
4> in the remainder of the procedure, consider each measId indicated in the condExecutionCond as a measId in the VarMeasConfig associated with the MCG measConfig;
2> for each measId included in the measIdList within VarMeasConfig indicated in the condExecutionCond, condExecutionCondSCG, or condExecutionCondPSCell of the condReconfigId:
3> if condExecutionCond, condExecutionCondSCG, and subsequentCondReconfig are included for the condReconfigId:
4> ignore the measId(s) in the condExecutionCond of the condReconfigId;
3> if the condTriggerConfig is not configured with nesEvent:
4> if the condEventId is associated with condEventT1, and if the entry condition applicable for this event associated with the condReconfigId, i.e. the event corresponding with the condEventId(s) of the corresponding condTriggerConfig within VarConditionalReconfig, is fulfilled for the applicable cell; or
4> if the condEventId is associated with condEventD1 or condEventD2, and if the entry conditions applicable for this event associated with the condReconfigId, i.e. the event corresponding with the condEventId(s) of the corresponding condTriggerConfig within VarConditionalReconfig, is fulfilled for the applicable cell during the corresponding timeToTrigger defined for this event within the VarConditionalReconfig; or
4> if the condEventId is associated with condEventA3, condEventA4, condEventA5, condEventA3H1, condEventA3H2, condEventA5H1 or condEventA5H2, and if the entry condition(s) applicable for this event associated with the condReconfigId, i.e. the event corresponding with the condEventId(s) of the corresponding condTriggerConfig within VarConditionalReconfig, is fulfilled for the applicable cells for all measurements after layer 3 filtering taken during the corresponding timeToTrigger defined for this event within the VarConditionalReconfig:
5> consider the event associated to that measId to be fulfilled;
4> if the measId for this event associated with the condReconfigId has been modified; or
4> if the condEventId is associated with condEventT1, and if the leaving condition applicable for this event associated with the condReconfigId, i.e. the event corresponding with the condEventId(s) of the corresponding condTriggerConfig within VarConditionalReconfig, is fulfilled for the applicable cell; or
4>if the condEventId is associated with condEventD1 or condEventD2, and if the leaving condition(s) applicable for this event associated with the condReconfigId, i.e. the event corresponding with the condEventId(s) of the corresponding condTriggerConfig within VarConditionalReconfig, is fulfilled for the applicable cell during the corresponding timeToTrigger defined for this event within the VarConditionalReconfig; or
4> if the condEventId is associated with condEventA3, condEventA4, condEventA5, condEventA3H1, condEventA3H2, condEventA5H1 or condEventA5H2, and if the leaving condition(s) applicable for this event associated with the condReconfigId, i.e. the event corresponding with the condEventId(s) of the corresponding condTriggerConfig within VarConditionalReconfig, is fulfilled for the applicable cells for all measurements after layer 3 filtering taken during the corresponding timeToTrigger defined for this event within the VarConditionalReconfig:
5> consider the event associated to that measId to be not fulfilled;
3> else:
4> if NES mode indication is received from lower layers, indicating that the NES-specific CHO execution condition of the PCell is enabled; and
4> if the entry condition(s) applicable for this event associated with the condReconfigId, i.e. the event corresponding with the condEventId(s) of the corresponding condTriggerConfig within VarConditionalReconfig, is fulfilled for the applicable cells for all measurements after layer 3 filtering taken during the corresponding timeToTrigger defined for this event within the VarConditionalReconfig:
5> consider the event associated to that measId to be fulfilled;
4> if the measId for this event associated with the condReconfigId has been modified; or
4> if NES mode indication is received from lower layers, indicating that the NES-specific CHO execution condition of the PCell is disabled; or
4> if the leaving condition(s) applicable for this event associated with the condReconfigId, i.e. the event corresponding with the condEventId(s) of the corresponding condTriggerConfig within VarConditionalReconfig, is fulfilled for the applicable cells for all measurements after layer 3 filtering taken during the corresponding timeToTrigger defined for this event within the VarConditionalReconfig:
5> consider the event associated to that measId to be not fulfilled;
2> if condExecutionCondPSCell is not configured:
3> if event(s) associated to all measId(s) within condTriggerConfig for the applicable cell are fulfilled:
4> consider the applicable cell, associated to that condReconfigId, as a triggered cell;
4> initiate the conditional reconfiguration execution, as specified in 5.3.5.13.5;
2> else:
3> if event(s) associated to all measId(s), as indicated in the condExecutionCond and condExecutionCondPSCell, within condTriggerConfig for a target candidate cell within the stored condRRCReconfig are fulfilled:
4> consider the target candidate PCell within the stored condRRCReconfig, associated to that condReconfigId, as a triggered PCell;
4> consider the target candidate PSCell within the stored condRRCReconfig, associated to that condReconfigId, as a triggered PSCell;
4> initiate the conditional reconfiguration execution, as specified in 5.3.5.13.5.
2> if one of the events associated to the measIds within condTriggerConfig for the applicable cell within the stored condRRCReconfig is not configured with nesEvent, and the other event associated to the measIds within condTriggerConfig for the applicable cell within the stored condRRCReconfig is configured with nesEvent, and at least one of them is fulfilled:
3> consider the applicable cell within the stored condRRCReconfig, associated to that condReconfigId, as a triggered cell;
3> initiate the conditional reconfiguration execution, as specified in 5.3.5.13.5;
NOTE 1: Up to 2 MeasId can be configured for each condReconfigId, if condExecutionCondPSCell is not configured. The conditional reconfiguration event of the 2 MeasId may have the same or different event conditions, triggering quantity, time to trigger, and triggering threshold.
NOTE 2: Void.
NOTE 3: For CHO with candidate SCG(s), up to 2 MeasId can be configured for condExecutionCond and up to 2 MeasId can be configured for condExecutionCondPSCell for each condReconfigId.

## 5.3.5.13.4a Conditional reconfiguration evaluation of SN initiated inter-SN CPC for EN-DC

The UE shall:
1> for each condReconfigurationId within the VarConditionalReconfiguration specified in TS 36.331[10]:
2> for each measId included in the measIdList within VarMeasConfig indicated in the CondReconfigExecCondSCG contained in the triggerConditionSN associated to the condReconfigurationId as specified in TS 36.331[10]:
3> if the entry condition(s) applicable for the event associated with that measId, is fulfilled for the applicable cells for all measurements after layer 3 filtering taken during the corresponding timeToTrigger defined for this event associated with that measId:
4> consider this event to be fulfilled;
3> if the measId for this event has been modified; or
3> if the leaving condition(s) applicable for this event associated with that measId, is fulfilled for the applicable cells for all measurements after layer 3 filtering taken during the corresponding timeToTrigger defined for this event associated with that measId:
4> consider this event associated to that measId to be not fulfilled;
2> if trigger conditions for all events associated with the measId(s) indicated in the CondReconfigExecCondSCG contained in the triggerConditionSN as specified in TS 36.331[10]), are fulfilled:
3> consider the target cell candidate within the RRCReconfiguration message contained in nr-SecondaryCellGroupConfig in the RRCConnectionReconfiguration message, as specified in TS 36.331[10], contained in the stored condReconfigurationToApply, associated to that condReconfigurationId as specified in TS 36.331[10]), clause 5.3.5.9.4, as a triggered cell;
3> initiate the conditional reconfiguration execution, as specified in TS 36.331[10]), clause 5.3.5.9.5;
NOTE: Void.

## 5.3.5.13.5 Conditional reconfiguration execution

The UE shall:
1> if more than one pair of triggered PCell and associated triggered PSCell exist:
2> select one of the triggered PCell(s) and the associated triggered PSCell(s) as the selected cells for conditional reconfiguration execution;
1> else if only one pair of triggered PCell and associated triggered PSCell exists:
2> consider the triggered PCell and the associated triggered PSCell as the selected cells for conditional reconfiguration execution;
1> else if more than one triggered cell exists:
2> select one of the triggered cells as the selected cell for conditional reconfiguration execution;
1> else:
2> consider the triggered cell as the selected cell for conditional reconfiguration execution;
1> for the selected cell(s) of conditional reconfiguration execution:
2> if the subsequentCondReconfig is included in the entry in VarConditionalReconfig containing the RRCReconfiguration message for the selected cell:
3> perform the actions as specified in 5.3.5.13.8;
2> else:
3> apply the stored condRRCReconfig of the selected cell and perform the actions as specified in 5.3.5.3;
NOTE: If multiple NR cells are triggered in conditional reconfiguration execution, it is up to UE implementation which one to select, e.g. the UE considers beams and beam quality to select one of the triggered cells for execution.

## 5.3.5.13.6 Subsequent CPAC reference configuration addition/removal

The UE shall:
1> if the scpac-ReferenceConfiguration is set to setup:
2> if scpac-ReferenceConfiguration exists within the VarConditionalReconfig:
3> replace the scpac-ReferenceConfiguration within the VarConditionalReconfig;
2> else:
3> store the scpac-ReferenceConfiguration within the VarConditionalReconfig;
1> else (if scpac-ReferenceConfiguration is set to release):
2> remove the scpac-ReferenceConfiguration within the VarConditionalReconfig;

## 5.3.5.13.7 sk-Counter configuration addition/modification/removal

The UE shall:
1> for each securityCellSetId received in the sk-CounterConfigToAddModList IE:
2> if an entry with the matching securityCellSetId exists in the sk-CounterConfigToAddModList within the VarConditionalReconfig:
3> replace the sk-CounterList within the VarConditionalReconfig with the sk-CounterList according to the received securityCellSetId;
2> else:
3> add a new entry for this securityCellSetId within the VarConditionalReconfig;
1> for each securityCellSetId value included in the sk-CounterConfigToReleaseList that is part of the current sk-CounterConfigToAddModList in VarConditionalReconfig:
2> remove the entry with the matching securityCellSetId from the sk-CounterConfigToAddModList;

## 5.3.5.13.8 Subsequent CPAC execution

Upon the conditional reconfiguration execution for subsequent CPAC, the UE shall:
1> if the selected subsequent CPAC candidate configuration is stored in MCG VarConditionalReconfig:
2> for each SRB/DRB in current UE configuration:
- keep the associated RLC, PDCP and SDAP entities, their state variables, buffers and timers;
- release all fields related to the SRB/DRB configuration except for srb-Identity, drb-Identity, and securityConfig;
2> release/clear all current dedicated radio configuration except for the following:
- the MCG C-RNTI;
- the AS security configurations associated with the master key and the secondary key;
- the logicalChannelIdentity and logicalChannelIdentityExt of RLC bearers configured in RLC-BearerConfig and the associated RLC entities, their state variables, buffers, and timers;
- the bh-LogicalChannelIdentity of BH RLC channels configured in BH-RLC-ChannelConfig and the associated RLC entities, their state variables, buffers, and timers;
- the UE variables VarConditionalReconfig and VarServingSecurityCellSetID;
- the logged measurement configuration;
- successPSCell-Config.
2> release/clear all current common radio configuration, except for the ServingCellConfigCommon of the PCell;
2> apply the default MAC Cell Group configuration for MCG MAC and SCG MAC as specified in 9.2.2;
2> use the default values specified in 9.2.3 for timers T310, T311 and constants N310, N311, where T310, N310, and N311 are for both MCG and SCG, and T311 is only for the MCG;
2> apply the default L1 parameter values as specified in corresponding physical layer specifications for the MCG and SCG;
1> else:
2> for each SRB/DRB in current UE configuration:
- keep the associated PDCP and SDAP entities, their state variables, buffers and timers;
- release all fields related to the SRB/DRB configuration except for srb-Identity, drb-Identity, and securityConfig;
2> release/clear all current dedicated radio configuration associated with the SCG except for the following:
- the AS security configurations associated with the secondary key;
- the UE variables VarConditionalReconfig;
- successPSCell-Config.
2> release/clear all current common radio configuration associated with the SCG;
2> apply the default MAC Cell Group configuration for the SCG MAC as specified in 9.2.2;
2> use the default values specified in 9.2.3 for timer T310 and constants N310 and N311 for the SCG ;
2> apply the default L1 parameter values as specified in corresponding physical layer specifications for the SCG;
1> if the securityCellSetId is included in the entry in VarConditionalReconfig containing the RRCReconfiguration message:
2> if servingSecurityCellSetId is not included within VarServingSecurityCellSetID; or
2> if the value of the securityCellSetId is not equal to the value of servingSecurityCellSetId within VarServingSecurityCellSetID:
3> consider the first sk-Counter value in the sk-CounterList associated with the securityCellSetId within the VarConditionalReconfig as the selected sk-Counter value, and perform security key update procedure as specified in 5.3.5.7;
3> remove the selected sk-Counter value from the sk-CounterList associated with the securityCellSetId within the VarConditionalReconfig;
3> if the current VarServingSecurityCellSetID includes servingSecurityCellSetId:
4> replace the value of servingSecurityCellSetId within VarServingSecurityCellSetID with the value of securityCellSetId associated with the selected cell;
3> else:
4> store the servingSecurityCellSetId within VarServingSecurityCellSetID with the value of securityCellSetId associated with the selected cell;
1> if the selected subsequent CPAC candidate configuration is stored in the SCG VarConditionalReconfig:
2> for each drb-Identity value included in each RadioBearerConfig in the selected subsequent CPAC candidate configuration that is part of the current UE configuration, the UE shall perform the following actions after the end of this procedure:
3> if the bearer is an AM DRB:
4> trigger the PDCP entity of the bearer to perform PDCP data recovery as specified in TS 38.323 [5];
3> re-establish the corresponding RLC entity as specified in TS 38.322 [4];
1> else:
2> for each drb-Identity value included in each RadioBearerConfig in the selected subsequent CPAC candidate configuration that is part of the current UE configuration, the UE shall perform the following actions after the end of this procedure:
3> if the keyToUse in the RadioBearerConfig is different from the keyToUse in the current UE configuration; or
3> if the bearer is associated with the secondary key (S-KgNB) as indicated by keyToUse in the current UE configuration and a new sk-Counter value has been selected due to the conditional reconfiguration execution for subsequent CPAC:
4> if the PDCP entity of this DRB is not configured with cipheringDisabled:
5> configure the PDCP entity with the ciphering algorithm and KUPenc key associated with the master key (KgNB) or the secondary key (S-KgNB), as indicated in keyToUse, i.e., the ciphering configuration shall be applied to all subsequent PDCP PDUs received and sent by the UE;
4> if the PDCP entity of this DRB is configured with integrityProtection:
5> configure the PDCP entity with the integrity protection algorithms according to securityConfig and apply the KUPint key associated with the master key (KgNB) or the secondary key (S-KgNB) as indicated in keyToUse;
4> if drb-ContinueROHC is included in pdcp-Config:
5> indicate to lower layer that drb-ContinueROHC is configured;
4> if drb-ContinueEHC-DL is included in pdcp-Config:
5> indicate to lower layer that drb-ContinueEHC-DL is configured;
4> if drb-ContinueEHC-UL is included in pdcp-Config:
5> indicate to lower layer that drb-ContinueEHC-UL is configured;
4> if drb-ContinueUDC is included in pdcp-Config:
5> indicate to lower layer that drb-ContinueUDC is configured;
4> re-establish the corresponding RLC entity as specified in TS 38.322 [4];
4> trigger the PDCP entity of the bearer to perform PDCP re-establishment as specified in TS 38.323 [5];
3> else:
4> if there is an associated SCG RLC bearer in the selected subsequent CPAC candidate configuration that is part of the current UE configuration:
5> re-establish the SCG RLC entity as specified in TS 38.322 [4];
4> if the RLC entity of the associated RLC bearer(s) is re-established; or
4> if an associated RLC bearer is released in the selected subsequent CPAC candidate configuration:
5> if the bearer is an AM DRB:
6> trigger the PDCP entity of the bearer to perform PDCP data recovery as specified in TS 38.323 [5];
2> for each srb-Identity included in RadioBearerConfig that is part of the current UE configuration and if the radio bearer is SRB3 or SRB5, the UE shall perform the following actions after the end of this procedure:
3> if a new sk-Counter value has been selected due to the conditional reconfiguration execution for subsequent CPAC:
4> configure the PDCP entity to apply the integrity protection algorithm and KRRCint key associated with the secondary key (S-KgNB) as indicated in keyToUse, i.e. the integrity protection configuration shall be applied to all subsequent messages received and sent by the UE, including the message used to indicate the successful completion of the procedure;
4> configure the PDCP entity to apply the ciphering algorithm and KRRCenc key associated with the secondary key (S-KgNB) as indicated in keyToUse, i.e. the ciphering configuration shall be applied to all subsequent messages received and sent by the UE, including the message used to indicate the successful completion of the procedure;
4> trigger the PDCP entity of SRB to perform PDCP re-establishment as specified in TS 38.323 [5];
3> else:
4> trigger the PDCP entity of SRB to perform SDU discard as specified in TS 38.323 [5];
3> re-establish the corresponding RLC entity as specified in TS 38.322 [4];
1> if scpac-ConfigComplete is not included within the VarConditionalReconfig for the selected cell:
2> if the subsequent CPAC candidate cell configuration is stored in MCG VarConditionalReconfig:
3> consider scpac-ReferenceConfiguration in MCG VarConditionalReconfig to be the current UE configuration;
2> else:
3> consider scpac-ReferenceConfiguration in SCG VarConditionalReconfig to be the current SCG configuration;
NOTE 1: When the UE considers the reference configuration to be the current UE configuration, the UE should store fields and configurations that are part of the reference configuration but should not execute any actions or procedures triggered by the reception of an RRCReconfiguration message which are described in clause 5.3.5.3.
1> apply the stored condRRCReconfig of the selected cell(s) and perform the actions as specified in 5.3.5.3;
1> release the radio bearer(s) and the associated logical channel(s) that are part of the current UE configuration but not part of the subsequent CPAC candidate configuration for the selected cell, or the subsequent CPAC reference configuration (in case the subsequent CPAC candidate configuration does not include scpac-ConfigComplete).
NOTE 2: When scpac-ConfigComplete is not included for the selected cell, before a subsequent CPAC execution, a UE implementation may generate and store an RRC reconfiguration message by applying the received subsequent CPAC candidate configuration on top of the subsequent CPAC reference configuration, and the stored RRC reconfiguration message is applied for subsequent CPAC execution. The UE needs to ensure that the RRC reconfiguration applied at the time of subsequent CPAC execution is in accordance with the latest received scpac-ReferenceConfiguration and condRRCReconfig for the subsequent CPAC configuration.

