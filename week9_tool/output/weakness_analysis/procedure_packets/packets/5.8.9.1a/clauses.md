# TS 38.331 v19.3.0 — 5.8.9.1a Sidelink radio bearer management

## 5 Procedures



## 5.8 Sidelink



## 5.8.9 Sidelink RRC procedure



## 5.8.9.1a Sidelink radio bearer management



## 5.8.9.1a.1 Sidelink DRB release

5.8.9.1a.1.1 Sidelink DRB release conditions
For NR sidelink communication, a sidelink DRB release is initiated in the following cases:
1> for groupcast, broadcast and unicast, if slrb-Uu-ConfigIndex (if any) of the sidelink DRB is included in sl-RadioBearerToReleaseList in sl-ConfigDedicatedNR; or
1> for groupcast and broadcast, if no sidelink QoS flow with data indicated by upper layers is mapped to the sidelink DRB for transmission, which is (re)configured by receiving SIB12 or SidelinkPreconfigNR; or
1> for groupcast, broadcast and unicast, if SL-RLC-BearerConfigIndex (if any) of the sidelink DRB is included in sl-RLC-BearerToReleaseList/sl-RLC-BearerToReleaseListSizeExt in sl-ConfigDedicatedNR; or
1> for unicast, if no sidelink QoS flow with data indicated by upper layers is mapped to the sidelink DRB for transmission, which is (re)configured by receiving SIB12 or SidelinkPreconfigNR, and if no sidelink QoS flow mapped to the sidelink DRB, which is (re)configured by receiving RRCReconfigurationSidelink, has data; or
1> for unicast, if SLRB-PC5-ConfigIndex (if any) of the sidelink DRB is included in slrb-ConfigToReleaseList in RRCReconfigurationSidelink or if sl-ResetConfig is included in RRCReconfigurationSidelink; or
1> for unicast, when the corresponding PC5-RRC connection is released due to sidelink RLF being detected, according to clause 5.8.9.3; or
1> for unicast, when the corresponding PC5-RRC connection is released due to upper layer request according to clause 5.8.9.5; or
1> for L2 U2U relay operation, when the corresponding end-to-end PC5 connection failure is detected according to clause 5.8.9.3a; or
1> for L2 U2U relay operation, when the corresponding end-to-end PC5-RRC connection is released due to upper layer request according to clause 5.8.9.5a.
5.8.9.1a.1.2 Sidelink DRB release operations
For each sidelink DRB, whose sidelink DRB release conditions are met as in clause 5.8.9.1a.1.1, the UE capable of NR sidelink communication that is configured by upper layers to perform NR sidelink communication shall:
1> for groupcast and broadcast; or
1> for unicast, if the sidelink DRB release was triggered after the reception of the RRCReconfigurationSidelink message; or
1> for unicast, after receiving the RRCReconfigurationCompleteSidelink message, if the sidelink DRB release was triggered due to the configuration received within the sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR or indicated by upper layers:
2> release the PDCP entity for NR sidelink communication associated with the sidelink DRB;
2> if SDAP entity for NR sidelink communication associated with this sidelink DRB is configured:
3> indicate the release of the sidelink DRB to the SDAP entity associated with this sidelink DRB (TS 37.324 [24], clause 5.3.3);
2> release SDAP entities for NR sidelink communication, if any, that have no associated sidelink DRB as specified in TS 37.324 [24] clause 5.1.2;
1> for groupcast and broadcast; or
1> for unicast, after receiving the RRCReconfigurationCompleteSidelink message, if the sidelink DRB release was triggered due to the configuration received within the sl-ConfigDedicatedNR:
2> for each sl-RLC-BearerConfigIndex included in the received sl-RLC-BearerToReleaseList/sl-RLC-BearerToReleaseListSizeExt that is part of the current UE sidelink configuration:
3> release the RLC entity and the corresponding logical channel for NR sidelink communication, associated with the sl-RLC-BearerConfigIndex.
1> if the sidelink DRB is a per-hop sidelink DRB (i.e. the UE is performing NR sidelink communication with a peer UE without via a L2 U2U Relay UE):
2> for unicast, if the sidelink DRB release was triggered due to the reception of the RRCReconfigurationSidelink message; or
2> for unicast, after receiving the RRCReconfigurationCompleteSidelink message, if the sidelink DRB release was triggered due to the configuration received within the SIB12, SidelinkPreconfigNR or indicated by upper layers:
3> release the RLC entity and the corresponding logical channel for NR sidelink communication associated with the sidelink DRB;
3> perform the sidelink UE information procedure in clause 5.8.3 for unicast if needed.
1> if the sidelink radio link failure is detected for a specific destination:
2> release the PDCP entity, RLC entity and the logical channel of the sidelink DRB for the specific destination.
1> if the UE is acting as a L2 U2U Remote UE, and if the end-to-end sidelink DRB release is triggered by end-to-end PC5 connection failure due to per-hop PC5 link failure, in accordance with clause 5.8.9.3a:
2> release the PDCP entity(ies) of the end-to-end sidelink DRB(s) for the specific end-to-end PC5 connection;
1> if the sidelink DRB is an end-to-end sidelink DRB in L2 U2U relay operation and the UE is acting as a L2 U2U remote UE:
2> trigger the UE information transfer procedure on sidelink as specified in 5.8.9.11.2;

## 5.8.9.1a.2 Sidelink DRB addition/modification

5.8.9.1a.2.1 Sidelink DRB addition/modification conditions
For NR sidelink communication, a sidelink DRB addition is initiated only in the following cases:
1> if any sidelink QoS flow is (re)configured by sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR and is to be mapped to one sidelink DRB, which is not established; or
1> if any sidelink QoS flow is (re)configured by RRCReconfigurationSidelink and is to be mapped to a sidelink DRB, which is not established;
1> if any sidelink QoS flow is (re)configured by source L2 U2U Remote UE and is mapped to an end-to-end sidelink DRB for transmission when the UE is acting as L2 U2U Relay UE;
The above conditions also apply to L2 U2U Remote UE for end-to-end sidelink DRB addition.
For NR sidelink communication, a sidelink DRB modification is initiated only in the following cases:
1> if any of the sidelink DRB related parameters is changed by sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR or RRCReconfigurationSidelink for one sidelink DRB, which is established;
The above conditions also apply to L2 U2U Remote UE for end-to-end sidelink DRB modification.
5.8.9.1a.2.2 Sidelink DRB addition/modification operations
For the sidelink DRB, whose sidelink DRB addition conditions are met as in clause 5.8.9.1a.2.1, the UE capable of NR sidelink communication that is configured by upper layers to perform NR sidelink communication shall:
1> for groupcast and broadcast; or
1> for unicast, if the sidelink DRB addition was triggered due to the reception of the RRCReconfigurationSidelink message; or
1> for unicast, after receiving the RRCReconfigurationCompleteSidelink message, if the sidelink DRB addition was triggered due to the configuration received within the sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR or indicated by upper layers:
2> if an SDAP entity for NR sidelink communication associated with the destination and the cast type of the sidelink DRB does not exist:
3> establish an SDAP entity for NR sidelink communication as specified in TS 37.324 [24] clause 5.1.1;
2> (re)configure the SDAP entity in accordance with the sl-SDAP-ConfigPC5 received in the RRCReconfigurationSidelink or sl-SDAP-Config received in sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR, associated with the sidelink DRB;
2> establish a PDCP entity for NR sidelink communication and configure it in accordance with the sl-PDCP-ConfigPC5 received in the RRCReconfigurationSidelink or sl-PDCP-Config received in sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR, associated with the sidelink DRB;
2> for a per-hop sidelink DRB (i.e. the UE is performing NR sidelink communication with a peer UE without via a L2 U2U Relay UE):
3> establish a RLC entity for NR sidelink communication and configure it in accordance with the sl-RLC-ConfigPC5 received in the RRCReconfigurationSidelink or sl-RLC-Config received in sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR, associated with sidelink DRB;
3> if this procedure was due to the reception of a RRCReconfigurationSidelink message:
4> configure the MAC entity with a logical channel in accordance with the sl-MAC-LogicalChannelConfigPC5 received in the RRCReconfigurationSidelink associated with the sidelink DRB, and perform the sidelink UE information procedure in clause 5.8.3 for unicast if needed;
3> else if this procedure was due to the reception of a RRCReconfigurationCompleteSidelink message:
4> configure the MAC entity with a logical channel associated with the sidelink DRB, in accordance with the sl-MAC-LogicalChannelConfig received in the sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR;
3> else (i.e. for groupcast/broadcast):
4> configure the MAC entity with a logical channel associated with the sidelink DRB, in accordance with the sl-MAC-LogicalChannelConfig received in the sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR and assign a new LCID to this logical channel.
1> if the DRB is an end-to-end sidelink DRB and the UE is acting as L2 U2U Remote UE:
2> trigger the UE information transfer procedure on sidelink as specified in 5.8.9.11.2;
NOTE 1: When a sidelink DRB addition is due to the configuration by RRCReconfigurationSidelink, it is up to UE implementation to select the sidelink DRB configuration as necessary transmitting parameters for the sidelink DRB, from the received sl-ConfigDedicatedNR (if in RRC_CONNECTED), SIB12 (if in RRC_IDLE/INACTIVE), SidelinkPreconfigNR (if out of coverage) with the same RLC mode as the one configured in RRCReconfigurationSidelink.
For the sidelink DRB, whose sidelink DRB modification conditions are met as in clause 5.8.9.1a.2.1, the UE capable of NR sidelink communication that is configured by upper layers to perform NR sidelink communication shall:
1> for groupcast and broadcast; or
1> for unicast, if the sidelink DRB modification was triggered due to the reception of the RRCReconfigurationSidelink message; or
1> for unicast, after receiving the RRCReconfigurationCompleteSidelink message, if the sidelink DRB modification was triggered due to the configuration received within the sl-ConfigDedicatedNR, SIB12 or SidelinkPreconfigNR:
2> reconfigure the SDAP entity of the sidelink DRB, in accordance with the sl-SDAP-ConfigPC5 received in the RRCReconfigurationSidelink or sl-SDAP-Config received in sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR, if included;
2> reconfigure the PDCP entity of the sidelink DRB, in accordance with the sl-PDCP-ConfigPC5 received in the RRCReconfigurationSidelink or sl-PDCP-Config received in sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR, if included;
2> reconfigure the RLC entity of the sidelink DRB, in accordance with the sl-RLC-ConfigPC5 received in the RRCReconfigurationSidelink or sl-RLC-Config received in sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR, if included;
2> reconfigure the logical channel of the sidelink DRB, in accordance with the sl-MAC-LogicalChannelConfigPC5 received in the RRCReconfigurationSidelink or sl-MAC-LogicalChannelConfig received in sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR, if included;
1> if the DRB is an end-to-end sidelink DRB and the UE is acting as L2 U2U Remote UE:
2> trigger the UE information transfer procedure on sidelink as specified in 5.8.9.11.2.

## 5.8.9.1a.3 Sidelink SRB release

The UE shall:
1> if a PC5-RRC connection release for a specific destination is requested by upper layers or AS layer; or
1> if the sidelink radio link failure is detected for a specific destination:
2> release the PDCP entity, RLC entity and the logical channel of the sidelink SRB for PC5-RRC message of the specific destination;
2> consider the PC5-RRC connection is released for the destination.
1> if PC5-S transmission for a specific destination is terminated in upper layers:
2> release the PDCP entity, RLC entity and the logical channel of the sidelink SRB(s) for PC5-S message of the specific destination if any;
1> if discovery transmission for a specific destination is terminated in upper layers:
2> release the PDCP entity, RLC entity and the logical channel of the sidelink SRB4 for discovery message of the specific destination;
1> if an end-to-end PC5-RRC connection release/failure is detected:
2> if the UE is acting L2 U2U Remote UE:
3> release the PDCP entity of the end-to-end sidelink SRB for the end-to-end PC5 connection;
2> release the association between the end-to-end sidelink SRB and the egress PC5 Relay RLC channel, and reconfigure SRAP configuration.

## 5.8.9.1a.4 Sidelink SRB addition

The UE shall:
1> if transmission of PC5-S message for a specific destination is requested by upper layers for sidelink SRB:
2> establish PDCP entity, RLC entity and the logical channel of a sidelink SRB for PC5-S message if needed, as specified in clause 9.1.1.4;
2> if in coverage on the frequency used for the NR sidelink communication as defined in TS 38.304 [20]:
3> indicate the allowed carrier for the RLC bearer of the SRB before the reception of initial RRCReconfigurationCompleteSidelink message which confirms SL CA carrier(s) addition as indicated in sl-FreqInfoList, to lower layer;
2> else:
3> indicate the allowed carrier for the RLC bearer of the SRB before the reception of initial RRCReconfigurationCompleteSidelink message which confirms SL CA carrier(s) addition as indicated in sl-PreconfigFreqInfoList, to lower layer;
1> if transmission of discovery message for a specific destination is requested by upper layers for sidelink SRB:
2> establish PDCP entity, RLC entity and the logical channel of a sidelink SRB4 for discovery message, as specified in clause 9.1.1.4;
1> if a PC5-RRC connection establishment for a specific destination is indicated by upper layers:
2> establish PDCP entity, RLC entity and the logical channel of a sidelink SRB for PC5-RRC message of the specific destination if needed, as specified in clause 9.1.1.4;
2> consider the PC5-RRC connection is established for the destination;
2> if in coverage on the frequency used for the NR sidelink communication as defined in TS 38.304 [20]:
3> indicate the allowed carrier for the RLC bearer of the SRB before the reception of initial RRCReconfigurationCompleteSidelink message which confirms SL CA carrier(s) addition, as indicated in sl-FreqInfoList, to lower layer;
2> else:
3> indicate the allowed carrier for the RLC bearer of the SRB before the reception of initial RRCReconfigurationCompleteSidelink message which confirms SL CA carrier(s) addition as specified in clause 5.8.9.1.9, as indicated in sl-PreconfigFreqInfoList, to lower layer;
1> for end-to-end SRB0/1/2/3:
2> if the UE is acting L2 U2U Remote UE:
3> consider the SL-U2U-RLC as specified in clause 9.1.1.4 as the egress PC5 Relay RLC channel;
4> associate this end-to-end sidelink SRB with the SL-U2U-RLC and configure the mapping between the end-to-end sidelink SRB and the egress PC5 Relay RLC channel to SRAP.

## 5.8.9.1a.5 Additional Sidelink RLC Bearer release



## 5.8.9.1a.5.1 Additional Sidelink RLC Bearer release conditions

For NR sidelink communication, additional sidelink RLC bearer release is initiated in the following cases:
1> for sidelink DRB, the release conditions are met as in clause 5.8.9.1a.1.1 for the associated sidelink DRB; or
1> for sidelink SRB 1/2/3, the release conditions are met as in clause 5.8.9.1a.3 for the associated sidelink SRB; or
1> for sidelink DRB, if SL-RLC-BearerConfigIndex (if any) of the sidelink DRB is included in sl-RLC-BearerToReleaseList in RRCReconfigurationSidelink; or
1> for sidelink DRB, if SL-RLC-BearerConfigIndex (if any) of the additional Sidelink RLC Bearer is included in sl-RLC-BearerToReleaseListSizeExt in sl-ConfigDedicatedNR;

## 5.8.9.1a.5.2 Additional Sidelink RLC Bearer release operation

The UE shall:
1> for groupcast and broadcast; or
1> for unicast, after receiving the RRCReconfigurationCompleteSidelink message, if the additional sidelink RLC bearer release was triggered due to the configuration received within the sl-ConfigDedicatedNR:
2> for each sl-RLC-BearerConfigIndex included in the received sl-RLC-BearerToReleaseListSizeExt in sl-ConfigDedicatedNR that is part of the current UE sidelink configuration:
3> release the RLC entity and the corresponding logical channel of the additional sidelink RLC bearer for NR sidelink communication, associated with the sl-RLC-BearerConfigIndex.
1> for unicast, if the additional sidelink RLC bearer release was triggered due to the reception of the RRCReconfigurationSidelink message:
2> for each SL-RLC-BearerConfigIndex included in received sl-RLC-BearerToReleaseList in RRCReconfigurationSidelink that is part of the current UE sidelink configuration:
3> release the RLC entity and the corresponding logical channel of the additional sidelink RLC bearer for NR sidelink communication associated with the SL-RLC-BearerConfigIndex;
1> for unicast, after receiving the RRCReconfigurationCompleteSidelink message, if the additional sidelink RLC bearer release was triggered due to the configuration received within the SIB12, SidelinkPreconfigNR or indicated by upper layers:
2> for each SL-RLC-BearerConfigIndex included in transmitted sl-RLC-BearerToReleaseList in RRCReconfigurationSidelink that is part of the current UE sidelink configuration:
3> release the RLC entity and the corresponding logical channel of the additional sidelink RLC bearer for NR sidelink communication associated with the SL-RLC-BearerConfigIndex;

## 5.8.9.1a.6 Additional Sidelink RLC Bearer addition/modification



## 5.8.9.1a.6.1 Additional Sidelink RLC Bearer addition/modification conditions

For NR sidelink communication, additional sidelink RLC bearer addition is initiated only in the following cases:
1> for unicast, for sidelink DRB, if SL-RLC-BearerConfig is received in sl-RLC-BearerToAddModList in the RRCReconfigurationSidelink for a slrb-PC5-ConfigIndex; or
1> for groupcast and broadcast, for sidelink DRB, if SL-RLC-BearerConfig is received in sl-RLC-BearerToAddModListSizeExt in sl-ConfigDedicatedNR for a sl-ServedRadioBearer; or
1> for unicast, for sidelink DRB, if SL-RLC-BearerConfig is received in sl-RLC-BearerToAddModListSizeExt in sl-ConfigDedicatedNR for a sl-ServedRadioBearer; or
1> for groupcast and broadcast, for sidelink DRB, if SL-RLC-BearerConfig is received in sl-RLC-BearerConfigListSizeExt in SIB12 or in SidelinkPreconfigNR for a sl-ServedRadioBearer, if the sidelink DRB has been established as in clause 5.8.9.1a.2 and has not been released as in clause 5.8.9.1a.1, and if the SL-TxProfile of all associated QoS flow(s) for the sl-ServedRadioBearer indicates backwardsIncompatible; or
1> for groupcast and broadcast, for sidelink DRB, if SL-RLC-BearerConfig is received in sl-RLC-BearerConfigListSizeExt in SIB12 or in SidelinkPreconfigNR for a sl-ServedRadioBearer, if the sidelink DRB has been established as in clause 5.8.9.1a.2 and has not been released as in clause 5.8.9.1a.1, and if the SL-TxProfile of at least one QoS flow for the sl-ServedRadioBearer indicates backwardsCompatible and UE decides to use PDCP duplication; or
1> for unicast, for sidelink DRB, if SL-RLC-BearerConfig is received in sl-RLC-BearerConfigListSizeExt in SIB12 or in SidelinkPreconfigNR for a sl-ServedRadioBearer, and if both UEs support PDCP duplication; or
1> for unicast, for sidelink SRB 1/2/3, if both UEs support PDCP duplication and UE decides to use PDCP duplication;
For NR sidelink communication, additional sidelink RLC bearer modification is initiated only in the following cases:
1> if any of the additional sidelink RLC bearer related parameters is changed by sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR or RRCReconfigurationSidelink for one additional sidelink RLC bearer, which is established;

## 5.8.9.1a.6.2 Additional Sidelink RLC Bearer addition/modification operation

For the additional Sidelink RLC bearer, whose addition conditions are met as in clause 5.8.9.1a.6.1, the UE capable of NR sidelink communication that is configured by upper layers to perform NR sidelink communication shall:
1> for groupcast and broadcast; or
1> for unicast, if the additional Sidelink RLC bearer addition was triggered due to the reception of the RRCReconfigurationSidelink message; or
1> for unicast, for DRB, after receiving the RRCReconfigurationCompleteSidelink message, if the additional Sidelink RLC bearer addition was triggered due to the configuration received within the sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR or indicated by upper layers; or
1> for unicast, for SRB, after receiving the RRCReconfigurationCompleteSidelink message, if the additional Sidelink RLC bearer addition was decided by UE:
2> establish an additional RLC entity for NR sidelink communication and configure it in accordance with each sl-RLC-ConfigPC5 received in the RRCReconfigurationSidelink or sl-RLC-Config received in sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR for SL DRB, or as specified in clause 9.1.1.4 for SL SRB;
2> if this procedure was for Sidelink DRB:
3> if this procedure was due to the reception of a RRCReconfigurationSidelink message:
4> configure the MAC entity with a logical channel in accordance with the sl-MAC-LogicalChannelConfigPC5 received in the RRCReconfigurationSidelink associated with the sidelink RLC entity;
3> else if this procedure was due to the reception of a RRCReconfigurationCompleteSidelink message:
4> configure the MAC entity with a logical channel associated with the sidelink RLC entity, in accordance with the sl-MAC-LogicalChannelConfig received in the sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR;
3> else (i.e. for groupcast/broadcast):
4> configure the MAC entity with a logical channel associated with the sidelink RLC entity, in accordance with the sl-MAC-LogicalChannelConfig received in the sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR and assign a new LCID to this logical channel.
3> if the UE is in RRC_CONNECTED:
4> indicate the allowed carriers for the two RLC bearers of the DRB, as indicated in sl-AllowedCarriers, to lower layer;
3> else:
4> indicate the allowed carriers for the two RLC bearers of the DRB, decided by UE implementation, from the sidelink carrier(s) mapped to the sidelink QoS flow(s) configured by the upper layer which is allowed carrier as indicated in sl-FregInfoList as specified in 5.8.9.1a.4 or is additional allowed carrier(s) as specified in 5.8.9.1b.1.2 and 5.8.9.1b.2.2, to lower layer, where the carrier indicated in sl-FreqInfoList is used for the RLC bearer if the SL-TxProfile of at least one associated QoS flow for the sl-ServedRadioBearer indicates backwardsCompatible, and the allowed carriers for the two RLC bearers are not overlapping with each other;
2> else (i.e., if this procedure was for Sidelink SRB):
3> configure the MAC entity with a logical channel associated with the sidelink RLC entity, as specified in clause 9.1.1.4.
3> if the UE is in RRC_CONNECTED and if sl-AllowedCarrierFreqSet1/sl-AllowedCarrierFreqSet2 are configured:
4> indicate the allowed carriers for the two RLC bearers of the SRB, as indicated in sl-AllowedCarrierFreqSet1/sl-AllowedCarrierFreqSet2, to lower layer;
3> else:
4> indicate the allowed carriers for the two RLC bearers of the SRB, decided by UE implementation, from the allowed carrier as indicated in sl-FregInfoList as specified in 5.8.9.1a.4 and additional allowed carrier(s) as specified in 5.8.9.1b.1.2 and 5.8.9.1b.2.2, to lower layer, where the allowed carriers for the two RLC bearers are not overlapping with each other;
For the additional Sidelink RLC bearer, whose modification conditions are met as in clause 5.8.9.1a.6.1, the UE capable of NR sidelink communication that is configured by upper layers to perform NR sidelink communication shall:
1> for groupcast and broadcast; or
1> for unicast, if the additional Sidelink RLC bearer modification was triggered due to the reception of the RRCReconfigurationSidelink message; or
1> for unicast, after receiving the RRCReconfigurationCompleteSidelink message, if the additional Sidelink RLC bearer modification was triggered due to the configuration received within the sl-ConfigDedicatedNR, SIB12 or SidelinkPreconfigNR:
2> reconfigure the RLC entity of the sidelink DRB, in accordance with the sl-RLC-ConfigPC5 received in the RRCReconfigurationSidelink or sl-RLC-Config received in sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR, if included;
2> reconfigure the logical channel of the sidelink DRB, in accordance with the sl-MAC-LogicalChannelConfigPC5 received in the RRCReconfigurationSidelink or sl-MAC-LogicalChannelConfig received in sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR, if included.

