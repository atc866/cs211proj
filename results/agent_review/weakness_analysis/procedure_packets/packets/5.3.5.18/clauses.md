# TS 38.331 v19.3.0 — 5.3.5.18 LTM configuration and execution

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

## 5.3.5.18 LTM configuration and execution



## 5.3.5.18.1 LTM configuration

The network configures the UE with one or more LTM candidate configurations within the LTM-Config IE.
An ltm-Config included within an RRCReconfiguration message received via SRB1 is for LTM on the MCG. It may include an SCG configuration and/or ltm-ServingCellNoSecurityChangeID.
An ltm-Config included within an RRCReconfiguration message either received via SRB3, or embedded in an RRCReconfiguration message received via SRB1 is for LTM on the SCG. It does not include any MCG configuration and does not include ltm-ServingCellNoSecurityChangeID.
An ltm-ConfigNRDC included within an RRCReconfiguration message received via SRB1 is for LTM on the SCG. It includes the MCG configuration and may include ltm-ServingCellNoSecurityChangeID.
In NR-DC, the UE may be configured simultaneously with an ltm-Config for MCG LTM, and an ltm-Config for SCG LTM, or be configured simultaneously with an ltm-Config for MCG LTM, and an ltm-ConfigNRDC for SCG LTM.
In this case, the following principles apply:
- the UE maintains independently the two ltm-Config, or the ltm-Config and the ltm-ConfigNRDC;
- the UE maintains two independent VarLTM-ServingCellNoResetID, one associated with each ltm-Config, or one associated with the ltm-Config and one associated with the ltm-ConfigNRDC;
- the UE maintains two independent VarLTM-ServingCellUE-MeasuredTA-ID, one associated with each ltm-Config, or one associated with the ltm-Config and one associated with the ltm-ConfigNRDC;
- the UE maintains two independent VarLTM-ServingCellNoSecurityChange, one associated with the ltm-Config and one associated with the ltm-ConfigNRDC (if both are configured);
- the UE independently performs all the procedures in clause 5.3.5.18 for each ltm-Config, or an ltm-Config and an ltm-ConfigNRDC, and the associated VarLTM-ServingCellNoResetID, VarLTM-ServingCellUE-MeasuredTA-ID, and VarLTM-ServingCellNoSecurityChange, unless explicitly stated otherwise.
The UE shall perform the following actions based on the received LTM-Config IE:
1> if the received LTM-Config includes ltm-ServingCellNoResetID:
2> if the current VarLTM-ServingCellNoResetID includes an ltm-ServingCellNoResetID:
3> replace the ltm-ServingCellNoResetID value within VarLTM-ServingCellNoResetID with the received ltm-ServingCellNoResetID;
2> else:
3> store the received ltm-ServingCellNoResetID in VarLTM-ServingCellNoResetID;
1> if the received LTM-Config includes ltm-ServingCellUE-MeasuredTA-ID:
2> if the current VarLTM-ServingCellUE-MeasuredTA-ID includes an ltm-ServingCellUE-MeasuredTA-ID:
3> replace the ltm-ServingCellUE-MeasuredTA-ID value within VarLTM-ServingCellUE-MeasuredTA-ID with the received ltm-ServingCellUE-MeasuredTA-ID;
2> else:
3> store the received ltm-ServingCellUE-MeasuredTA-ID in VarLTM-ServingCellUE-MeasuredTA-ID;
1> if the received LTM-Config includes ltm-ServingCellNoSecurityChangeID:
2> if the current VarLTM-ServingCellNoSecurityChange includes an ltm-ServingCellNoSecurityChangeID:
3> replace the ltm-ServingCellNoSecurityChangeID value within VarLTM-ServingCellNoSecurityChange with the received ltm-ServingCellNoSecurityChangeID;
2> else:
3> store the received ltm-ServingCellNoSecurityChangeID in VarLTM-ServingCellNoSecurityChange;
1> if the received LTM-Config includes the ltm-CandidateToReleaseList:
2> perform the LTM candidate configuration release as specified in 5.3.5.18.2;
1> if the received LTM-Config includes the ltm-CandidateToAddModList:
2> perform the LTM candidate configuration addition or modification as specified in 5.3.5.18.3;
1> if the received LTM-Config includes the field ltm-ServingCellExecutionCondition:
2> perform LTM cell switch execution conditions modification as specified in 5.3.5.18.1a;
1> reconfigure the UE according to all other fields of the received LTM-Config IE.

## 5.3.5.18.1a LTM cell switch execution conditions modification

The UE shall:
1> clear the entry in VarLTM-ExecutionConditionList;
1> if the UE is performing LTM cell switch conditions evaluation based on L1 measurements:
2> request lower layers to stop the LTM cell switch conditions evaluation based on L1 measurements for all the LTM candidate configurations;
1> if the UE is performing LTM cell switch conditions evaluation based on L3 measurements:
2> stop the LTM cell switch conditions evaluation based on L3 measurements for all the LTM candidate configurations as specified in 5.3.5.18.8;
1> if this procedure is triggered by reconfiguration with sync due to an LTM cell switch execution as specified in 5.3.5.5.2 and if ltm-ExecutionCondition is set to setup in the LTM-Candidate IE to which LTM cell switch is performed:
2> store ltm-ExecutionCondition in VarLTM-ExecutionConditionList;
1> else if this procedure is triggered by LTM configuration as specified in 5.3.5.18.1 and if ltm-ServingCellExecutionCondition is set to setup:
2> store ltm-ServingCellExecutionCondition in VarLTM-ExecutionConditionList;
1> for each LTM-ExecutionCondition in VarLTM-ExecutionConditions:
2> if l3-Conditions is included in the LTM-ExecutionCondition:
3> perform the LTM cell switch conditions evaluation based on L3 measurements as specified in 5.3.5.18.8 according to the LTM-ExecutionCondition;
2> else if l1-Conditions is included in the LTM-ExecutionCondition:
3> request lower layers to initiate the LTM cell switch conditions evaluation based on L1 measurements according to the received field ltm-ExecutionCondition;

## 5.3.5.18.2 LTM candidate configuration release

The UE shall:
1> for each ltm-CandidateId value included in the ltm-CandidateToReleaseList that is part of the current UE configuration:
2> remove the corresponding LTM-Candidate.

## 5.3.5.18.3 LTM candidate configuration addition/modification

The UE shall:
1> for each ltm-CandidateId value included in the ltm-CandidateToAddModList:
2> if the current UE configuration contains an LTM-Candidate with the ltm-CandidateId value:
3> reconfigure the corresponding LTM-Candidate in accordance with the received LTM-Candidate;
2> else:
3> add the received LTM-Candidate;
2> if the LTM-Candidate with the received ltm-CandidateId value includes ltm-UE-MeasuredTA-ID:
3> if the value of ltm-UE-MeasuredTA-ID is equal to the value of ltm-ServingCellUE-MeasuredTA-ID within VarLTM-ServingCellUE-MeasuredTA-ID:
4> inform lower layers that the UE is configured with UE-based TA measurements for this LTM-Candidate;
3> else:
4> inform lower layers that the UE is not configured with UE-based TA measurements for this LTM-Candidate;
2> else:
3> inform lower layers that the UE is not configured with UE-based TA measurements for this LTM-Candidate.

## 5.3.5.18.4 Void



## 5.3.5.18.5 Void



## 5.3.5.18.6 LTM cell switch execution

Upon the indication by lower layers that an LTM cell switch procedure is triggered, or upon performing LTM cell switch following cell selection performed while timer T311 was running, as specified in 5.3.7.3, or upon the fulfilment of LTM cell switch execution conditions, the UE shall:
NOTE 000: Network may transmit an LTM cell switch command MAC CE (see TS 38.321 [3]) for an LTM candidate configuration for which LTM cell switch execution conditions are configured.
1> if this procedure is triggered due to fulfilment of LTM cell switch execution conditions:
2> if more than one LTM candidate configuration has triggered this procedure:
3> select one of the LTM candidate configurations as the selected cell for the LTM cell switch execution;
2> else:
3> consider the triggered LTM candidate configuration as the selected cell for the LTM cell switch execution;
2> if this procedure is triggered due to the fulfillment of an event based on L3 measurements according to clause 5.3.5.18.8:
3> inform lower layers that an event based on L3 measurements to perform an LTM cell switch procedure is fulfilled and indicate the selected target configuration ID;
1> if the LTM cell switch is triggered on the MCG; or
1> if the LTM cell switch is triggered on the SCG and the LTM candidate configuration to be applied is configured via ltm-ConfigNRDC:
2> release/clear all current dedicated and common radio configurations which have neither been received via SRB1 within mrdc-SecondaryCellGroup, nor via SRB3 except for the following:
- the radio bearer configuration (configured via RadioBearerConfig)
- the logicalChannelIdentity and logicalChannelIdentityExt of RLC bearers configured in RLC-BearerConfig and the associated RLC entities, their state variables, buffers, and timers, except for triggering the associated RLC entities to reset the variable RETX_COUNT its initial value, as specified in TS 38.322 [4];
- the bh-LogicalChannelIdentity of BH RLC channels configured in BH-RLC-ChannelConfig and the associated RLC entities, their state variables, buffers, and timers, except for triggering the associated RLC entities to reset the variable RETX_COUNT its initial value, as specified in TS 38.322 [4];
- the UE variables VarLTM-ServingCellNoResetID and VarLTM-ServingCellUE-MeasuredTA-ID associated with the ltm-Config for LTM on the MCG;
- the UE variable VarLTM-ServingCellNoSecurityChange for LTM on the MCG;
- the ltm-Config and ltm-ConfigNRDC (if configured);
- the MCG C-RNTI;
- the AS security configurations associated with the master key;
- the logged measurement configuration;
- the successHO-Config;
3> if the LTM cell switch is triggered on the SCG and the LTM candidate configuration to be applied is configured via ltm-ConfigNRDC:
- the ServingCellConfigCommon of the PCell;
1> if the LTM cell switch is triggered on the SCG:
2> release/clear all current dedicated and common radio configurations which have been received either via SRB1 within mrdc-SecondaryCellGroup, or via SRB3 except for the following:
- the radio bearer configuration (configured via RadioBearerConfig IE)
- the logicalChannelIdentity and logicalChannelIdentityExt of RLC bearers configured in RLC-BearerConfig and the associated RLC entities, their state variables, buffers, and timers, except for triggering the associated RLC entities to reset the variable RETX_COUNT its initial value, as specified in TS 38.322 [4];
- the bh-LogicalChannelIdentity of BH RLC channels configured in BH-RLC-ChannelConfig and the associated RLC entities, their state variables, buffers, and timers, except for triggering the associated RLC entities to reset the variable RETX_COUNT its initial value, as specified in TS 38.322 [4];
- the UE variables VarLTM-ServingCellNoResetID and VarLTM-ServingCellUE-MeasuredTA-ID associated with the ltm-Config or ltm-ConfigNRDC for LTM on the SCG;
- the UE variable VarLTM-ServingCellNoSecurityChange for LTM on the SCG;
- the ltm-Config;
- the AS security configurations associated with the secondary key;
1> for each SRB/DRB in the current UE configuration:
2> if the LTM cell switch is triggered on the MCG and the SRB/DRB using the master key; or
2> if the LTM cell switch is triggered on the SCG and the SRB/DRB using the secondary key:
3> keep the associated PDCP and SDAP entities, their state variables, buffers and timers;
3> release all fields related to the SRB/DRB configuration except for srb-Identity and drb-Identity;
3> apply the default SRB configuration defined in 9.2.1 for the corresponding SRB;
NOTE 00: For all radio bearers and RLC bearers included in the LTM candidate configuration to be applied at an LTM cell switch execution (i.e., as derived from the LTM reference configuration and the LTM candidate configuration), even if those radio bearers and RLC bearers were configured before the LTM cell switch execution, the network includes fields as specified for the initial setup of radio bearers and RLC bearers and sets the values previously stored by the UE for the fields that cannot be modified according to presence conditions or field descriptions.
1> apply the default L1 parameter values as specified in corresponding physical layer specifications except for the parameters for which values are provided in SIB1;
1> use the default values specified in 9.2.3 for timers T310, T311 and constants N310, N311 associated with the cell group(s) for which the RRCReconfiguration message is applied due to the triggered LTM cell switch procedure, where T310, N310, and N311 are for both MCG and SCG, and T311 is only for the MCG;
1> apply the default MAC Cell Group configuration as specified in 9.2.2 for the cell group(s) for which the RRCReconfiguration message is applied due to the triggered LTM cell switch procedure;
1> if ltm-ServingCellNoSecurityChange within VarLTM-ServingCellNoSecurityChange is not empty and if the value of ltm-NoSecurityChangeID contained in the LTM-Candidate IE in ltm-Config or ltm-ConfigNRDC indicated by lower layers or for the selected cell in accordance with 5.3.7.3 is not equal to the value of ltm-ServingCellNoSecurityChange within VarLTM-ServingCellNoSecurityChange:
2> for each RLC bearer that is part of the current UE configuration for the cell group for which the LTM cell switch is procedure is triggered:
3> perform RLC bearer release procedure as specified in 5.3.5.5.3;
2> if the LTM cell switch is triggered on the MCG:
3> at the end of the procedure, update the master security key by performing the AS security key update procedure as specified in 5.3.5.7 after applying the LTM configuration in ltm-CandidateConfig within the LTM-Candidate IE in ltm-Config;
2> else if the LTM cell switch is triggered on the SCG:
3> consider the first sk-Counter value in the ltm-SK-Counters within the VarLTM-ServingCellNoSecurityChange associated to the field ltm-NoSecurityChangeID as the selected sk-Counter value, and, at the end of the procedure, update the secondary key by performing security key update procedure as specified in 5.3.5.7 after applying the LTM configuration in ltm-CandidateConfig within the LTM-Candidate IE in ltm-ConfigNRDC;
3> remove the selected sk-Counter value from the ltm-SK-Counters within the VarLTM-ServingCellNoSecurityChange;
2> at the end of the procedure, for each drb-Identity value that is part of the current UE configuration:
3> if the LTM cell switch is triggered on the MCG; or
3> if the LTM cell switch is triggered on the SCG and this DRB is using the secondary key; or
3> if the LTM cell switch is triggered on the SCG and the keyToUse for this DRB is changed:
4> if the PDCP entity of this DRB is not configured with cipheringDisabled:
5> configure the PDCP entity with the ciphering algorithm and KUPenc key associated with the master key (KgNB) or secondary key (S-KgNB), as indicated in keyToUse, i.e. the ciphering configuration shall be applied to all subsequent PDCP PDUs received and sent by the UE;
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
4> re-establish the PDCP entity of this DRB as specified in TS 38.323 [5], clause 5.1.2;
3> else if LTM cell switch is triggered on the SCG and this DRB is using the master key:
4> if the RLC entity of an RLC bearer associated with this DRB is re-established or released during LTM cell switch execution:
5> if this DRB is an AM DRB:
6> after the end of this procedure, trigger the PDCP entity of this DRB to perform data recovery as specified in TS 38.323 [5], after applying the LTM configuration in ltm-CandidateConfig within LTM-Candidate IE in ltm-Config or ltm-ConfigNRDC;
2> at the end of the procedure, for each srb-Identity value that is part of the current UE configuration:
3> if the LTM cell switch is triggered on the MCG; or
3> if the LTM cell switch is triggered on the SCG and the SRB is using the secondary key:
4> configure the PDCP entity to apply the integrity protection algorithm and KRRCint key associated with the master key (KgNB) or the secondary key (S-KgNB), as indicated in keyToUse, i.e. the integrity protection configuration shall be applied to all subsequent messages received and sent by the UE, including the message used to indicate the successful completion of the procedure;
4> configure the PDCP entity to apply the ciphering algorithm and KRRCenc key associated with the master key (KgNB) or the secondary key (S-KgNB) as indicated in keyToUse, i.e. the ciphering configuration shall be applied to all subsequent messages received and sent by the UE, including the message used to indicate the successful completion of the procedure;
4> re-establish the PDCP entity of this SRB as specified in TS 38.323 [5];
2> replace the value of ltm-ServingCellNoSecurityChangeID in VarLTM-ServingCellNoSecurityChange with the value of ltm-NoSecurityChangeID in the LTM-Candidate in ltm-Config or ltm-ConfigNRDC indicated by lower layers or for the selected cell in accordance with 5.3.7.3;
1> else:
2> if the LTM-Candidate IE in ltm-Config or ltm-ConfigNRDC indicated by lower layers or for the selected cell in accordance with 5.3.5.18.8 or 5.3.7.3 does not contain the field ltm-NoResetID and if the UE does not have any value stored of ltm-ServingCellNoResetID within VarLTM-ServingCellNoResetID; or
2> if the value of field ltm-NoResetID contained within the LTM-Candidate IE in ltm-Config or ltm-ConfigNRDC indicated by lower layers or for the selected cell in accordance with 5.3.5.18.8 or 5.3.7.3 is not equal to the value of ltm-ServingCellNoResetID within VarLTM-ServingCellNoResetID:
3> for each logicalChannelIdentity and logicalChannelIdentityExt that is part of the current UE configuration for the cell group for which the LTM cell switch procedure is triggered:
4> if servedRadioBearer is set to drb-Identity:
5> after the end of this procedure, re-establish the corresponding RLC entity as specified in TS 38.322 [4], after applying the LTM configuration in ltm-CandidateConfig within the LTM-Candidate IE in ltm-Config or ltm-ConfigNRDC;
3> for each bh-LogicalChannelIdentity that is part of the current UE configuration for the cell group for which the LTM cell switch procedure is triggered:
4> after the end of this procedure, re-establish the corresponding RLC entity as specified in TS 38.322 [4], after applying the LTM configuration in ltm-CandidateConfig within the LTM-Candidate IE in ltm-Config or ltm-ConfigNRDC;
3> for each drb-Identity value that is part of the current UE configuration:
4> if this DRB is an AM DRB and RLC entity of an RLC bearer associated with this DRB is re-established at the end of this procedure:
5> after the end of this procedure, trigger the PDCP entity of this DRB to perform data recovery as specified in TS 38.323 [5], after applying the LTM configuration in ltm-CandidateConfig within LTM-Candidate IE in ltm-Config or ltm-ConfigNRDC;
1> if the value of field ltm-NoResetID contained within the LTM-Candidate IE in ltm-Config or ltm-ConfigNRDC indicated by lower layers or for the selected cell in accordance with 5.3.5.18.8 or 5.3.7.3 is not equal to the value of ltm-ServingCellNoResetID within VarLTM-ServingCellNoResetID:
2> replace the value of ltm-ServingCellNoResetID in VarLTM-ServingCellNoResetID with the value of ltm-NoResetID in the LTM-Candidate in ltm-Config or ltm-ConfigNRDC indicated by lower layers or for the selected cell in accordance with 5.3.5.18.8 or 5.3.7.3;
1> if the LTM-Candidate IE in ltm-Config or ltm-ConfigNRDC indicated by lower layers or for the selected cell in accordance with 5.3.5.18.8 or 5.3.7.3 contains the field ltm-UE-MeasuredTA-ID:
2> if the value of ltm-UE-MeasuredTA-ID is not equal to the value of ltm-ServingCellUE-MeasuredTA-ID within VarLTM-ServingCellUE-MeasuredTA-ID:
3> replace the value of ltm-ServingCellUE-MeasuredTA-ID in VarLTM-ServingCellUE-MeasuredTA-ID with the value received within ltm-UE-MeasuredTA-ID;
3> for each LTM-Candidate IE in ltm-Config or ltm-ConfigNRDC that includes the LTM-Candidate IE indicated by lower layers or for the selected cell in accordance with this procedure or clause 5.3.7.3:
4> if the value of ltm-UE-MeasuredTA-ID within LTM-Candidate IE is equal to the value of ltm-ServingCellUE-MeasuredTA-ID within VarLTM-ServingCellUE-MeasuredTA-ID:
5> inform lower layers that the UE is configured with UE-based TA measurements for the LTM-Candidate;
4> else:
5> inform lower layers that the UE is not configured with UE-based TA measurements for the LTM-Candidate;
NOTE 0: The UE is not expected to perform UE-based TA measurements for an SpCell.
1> if ltm-ConfigComplete is not included within the LTM-Candidate IE in ltm-Config or ltm-ConfigNRDC indicated by lower layers or for the selected cell in accordance with this procedure or clause 5.3.7.3:
2> consider ltm-ReferenceConfiguration in ltm-Config or ltm-ConfigNRDC, associated with the cell group for which the LTM cell switch procedure is triggered, to be the current UE configuration for the fields and configurations to be released by the actions above in this procedure;
2> if measConfig is included within ltm-ReferenceConfiguration in ltm-Config or ltm-ConfigNRDC;
3> perform the measurement configuration procedure as specified in clause 5.5.2 by considering the measConfig within ltm-ReferenceConfiguration in ltm-Config or ltm-ConfigNRDC as the received measConfig:
NOTE 1: When the UE considers the reference configuration to be the current UE configuration, the UE should store fields and configurations that are part of the reference configuration but should not execute any actions or procedures triggered by the reception of an RRCReconfiguration message which are described in clause 5.3.5.3, unless specified otherwise in this clause.
1> if the LTM cell switch is triggered by an indication from lower layers:
2> apply the RRCReconfiguration message in ltm-CandidateConfig within LTM-Candidate IE in ltm-Config or ltm-ConfigNRDC identified by the LTM candidate configuration identity received from lower layers according to clause 5.3.5.3;
1> else (LTM cell switch triggered upon cell selection performed while timer T311 was running or upon the fulfilment of LTM cell switch execution conditions (as specified in clause 5.3.5.18.8)):
2> apply the RRCReconfiguration message in ltm-CandidateConfig within LTM-Candidate IE in ltm-Config related to the LTM candidate configuration identity for the selected cell (i.e., in accordance with this procedure or clause 5.3.7.3) according to clause 5.3.5.3;
1> if the LTM cell switch is triggered on the MCG:
2> release the radio bearer(s) using the master key and the MCG logical channel(s) that were part of the UE configuration before this LTM cell switch procedure but not part of the LTM candidate configuration either indicated by lower layers or for the selected cell in accordance with 5.3.5.18.8 or 5.3.7.3, or the LTM reference configuration (in case the LTM candidate configuration does not include ltm-ConfigComplete);
1> else, if the LTM cell switch is triggered on the SCG:
2> release the radio bearer(s) using the secondary key and the SCG logical channel(s) that were part of the UE configuration before this LTM cell switch procedure but not part of the LTM candidate configuration either indicated by lower layers or the LTM reference configuration (in case the LTM candidate configuration does not include ltm-ConfigComplete).
NOTE 2: When ltm-ConfigComplete is not included for an LTM candidate configuration, before an LTM cell switch is triggered a UE implementation may generate and store an RRCReconfiguration message by applying the received LTM candidate configuration on top of the LTM reference configuration, and the stored RRCReconfiguration message is applied when the LTM cell switch is triggered. It is up to the UE to ensure that the RRC reconfiguration applied at the time of LTM cell switch is in accordance with the latest LTM reference configuration and LTM candidate configuration.
NOTE 3: For the actions the UE should perform at the end of this procedure, the UE should first update the security (if necessary) and then proceed with the bearer handling (e.g., re-establish PDCP, re-establish RLC).

## 5.3.5.18.7 LTM configuration release

For the cell group for which the LTM configuration release procedure is triggered, the UE shall:
1> remove the entry within VarLTM-ServingCellNoResetID;
1> remove the entry within VarLTM-ServingCellUE-MeasuredTA-ID;
1> remove the entries within VarLTM-ServingCellNoSecurityChange;
1> if the release of the LTM configuration is for the SCG:
2> if there is an ltm-Config associated with the SCG;
3> release the ltm-Config associated with the SCG;
2> else if there is an ltm-ConfigNRDC:
3> release the ltm-ConfigNRDC:
1>else:
2> perform LTM cell switch execution conditions modification as specified in 5.3.5.18.1a;
2> release ltm-Config associated to the MCG.

## 5.3.5.18.8 LTM cell switch conditions evaluation based on L3 measurements

The UE shall:
1> for each entry in the VarLTM-ExecutionConditionList which has the l3-Conditions configured:
2> for each measId indicated in the l3-Conditions which has a corresponding measId in the VarMeasConfig associated with the MCG measConfig:
3> if the condEventId related to this measId is associated with condEventA3 or condEventA5, and if the entry condition applicable for this event is fulfilled for the ltm-CandidatePCI related to the ltm-CandidateId for all measurements after layer 3 filtering taken during the corresponding timeToTrigger defined for this event:
4> consider the event associated to this measId to be fulfilled for the ltm-CandidateId associated to the measId;
3> if the condEventId related to this measId is associated with condEventA3 or condEventA5, and if the leaving condition applicable for this event is fulfilled for the ltm-CandidatePCI related to the ltm-CandidateId for all measurements after layer 3 filtering taken during the corresponding timeToTrigger defined for this event:
4> consider the event associated to this measId to be not fulfilled for the ltm-CandidateId associated to the measId;
1> if event(s) associated with all measId(s) for an ltm-CandidateId within the LTM-ExecutionConditionList IE are fulfilled:
2> perform the LTM cell switch procedure for the LTM candidate configuration associated to the ltm-CandidateId according to the actions specified in 5.3.5.18.6.

## 5.3.5.18.9 LTM sk-Counter configuration addition/modification

The UE shall:
1> for each ltm-NoSecurityChangeID received in ltm-SK-CounterConfigToAddModList:
2> if an entry with the matching ltm-NoSecurityChangeID exists in the ltm-SK-Counters within the VarLTM-ServingCellNoSecurityChange:
3> replace the sk-CounterList within the VarLTM-ServingCellNoSecurityChange with the sk-CounterList according to the received ltm-NoSecurityChangeID;
2> else:
3> add a new entry for this ltm-NoSecurityChangeID within the VarLTM-ServingCellNoSecurityChange.

## 5.3.5.18.10 LTM sk-Counter configuration release

The UE shall:
1> for each ltm-NoSecurityChangeID value included in the ltm-SK-CounterConfigToReleaseList that is part of the current ltm-SK-Counters in VarLTM-ServingCellNoSecurityChange:
2> remove the entry with the matching ltm-NoSecurityChangeID from the ltm-SK-Counters in VarLTM-ServingCellNoSecurityChange.

