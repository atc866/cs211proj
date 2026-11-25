# TS 38.331 v19.3.0 — 5.8.9.7 PC5 Relay RLC channel management for L2 U2N or U2U relay

## 5 Procedures



## 5.8 Sidelink



## 5.8.9 Sidelink RRC procedure



## 5.8.9.7 PC5 Relay RLC channel management for L2 U2N or U2U relay



## 5.8.9.7.0 Deriviation of PC5 Relay RLC channel configuration

An L2 U2U Remote UE/L2 U2U Relay UE in RRC_IDLE or in RRC_INACTIVE or out of coverage shall derive PC5 Relay RLC channel configuration based on the per-hop QoS requirements. The update of the PC5 Relay RLC channel configuration can be triggered upon reception of the UEInformationRequestSidelink or UEInformationResponseSidelink due to the update of the per-hop QoS requirements, as described in clause 5.8.9.11.3 and 5.8.9.11.4, or upon detection of end-to-end PC5 connection failure/release, as described in clause 5.8.9.3a and 5.8.9.3b. The UE shall perform PC5 Relay RLC channel release/addition/modification procedure when the corresponding PC5 Relay RLC channel configuration is released/added/modified.
The source L2 U2U Remote UE and L2 U2U Relay UE derive the configuration for the corresponding PC5 Relay RLC channel based on SIB12/Preconfiguration, as follows:
- The source L2 U2U Remote UE derives the configuration for the PC5 Relay RLC channel(s) between the source L2 U2U Remote UE and L2 U2U Relay UE (i.e. the first hop PC5 Relay RLC channel(s)), by aggregating the QoS profile(s) of the QoS flow(s) with split QoS information on the first hop into a per-SLRB level QoS profile for each end-to-end sidelink DRB as described in clause 5.8.9.11.4, and considering the SL-RLC-BearerConfig in either sl-RLC-BearerConfigList or sl-RLC-BearerPreConfigList (linked to the SL-RadioBearerConfig which matches the per-SLRB level QoS profile) as the first hop PC5 Relay RLC channel configuration.
- The L2 U2U Relay UE derives the configuration for the PC5 Relay RLC channel(s) between L2 U2U Relay UE and the target L2 U2U Remote UE (i.e. the second hop PC5 Relay RLC channel(s)), by aggregating the QoS profile(s) of the QoS flow(s) with split QoS information on the second hop into a per-SLRB level QoS profile for each end-to-end sidelink DRB as described in clause 5.8.9.11.3, and considering the SL-RLC-BearerConfig in either sl-RLC-BearerConfigList or sl-RLC-BearerPreConfigList (linked to the SL-RadioBearerConfig which matches the per-SLRB level QoS profile) as the second hop PC5 Relay RLC channel configuration.

## 5.8.9.7.1 PC5 Relay RLC channel release

The UE shall:
1> if the PC5 Relay RLC channel release was triggered after the reception of the RRCReconfigurationSidelink message; or
1> after receiving the RRCReconfigurationCompleteSidelink message, if the PC5 Relay RLC channel release was triggered due to the configuration received within the sl-ConfigDedicatedNR:
2> for each SL-RLC-ChannelID in sl-RLC-ChannelToReleaseList received in sl-ConfigDedicatedNR within RRCReconfiguration, or for each SL-RLC-ChannelID included in the received sl-RLC-ChannelToReleaseListPC5 that is part of the current UE sidelink configuration:
3> release the RLC entity and the corresponding logical channel associated with the SL-RLC-ChannelID;
1> after receiving the RRCReconfigurationCompleteSidelink message, if the PC5 Relay RLC channel release was triggered based on the derivation of PC5 Relay RLC channel configuration for end-to-end sidelink DRB(s) as specified in 5.8.9.7.0:
2> release the RLC entity and the corresponding logical channel;
1> if the PC5 Relay RLC channel release was triggered for a specific destination by upper layers as specified in 5.8.9.5, or due to sidelink RLF as specified in 5.8.9.3:
2> release the RLC entity and the corresponding logical channel associated with the SL-RLC-ChannelID of the specific destination.

## 5.8.9.7.2 PC5 Relay RLC channel addition/modification

Upon PC5-RRC connection establishment between the L2 U2N Relay UE and L2 U2N Remote UE, the L2 U2N Relay UE shall:
1> establish a SRAP entity as specified in TS 38.351 [66], if no SRAP entity has been established;
1> apply RLC specified configuration of SL-RLC0 as specified in clause 9.1.1.4:
1> apply RLC default configuration of SL-RLC1 as defined in clause 9.2.4 if the L2 U2N Relay UE is in RRC_IDLE/INACTIVE state;
Upon PC5-RRC connection establishment between two UEs for L2 U2U relay operation, the L2 U2U Relay UE and the L2 U2U Remote UE shall:
1> establish a SRAP entity as specified in TS 38.351 [66], if no SRAP entity has been established;
1> apply RLC specified configuration of SL-U2U-RLC as specified in clause 9.1.1.4;
A L2 U2N relay UE initiates a PC5 Relay RLC channel addition towards a L2 U2N Remote UE if the sl-RLC-ChannelID received in sl-ConfigDedicatedNR is indicated for this L2 U2N Remote UE in accordance with sl-SRAP-ConfigRelay, and a PC5 Relay RLC channel with the received sl-RLC-ChannelID was not configured before.
The UE shall:
1> if the PC5 Relay RLC channel addition/modification was triggered due to the reception of the RRCReconfigurationSidelink message; or
1> after receiving the RRCReconfigurationCompleteSidelink message, if the PC5 Relay RLC channel addition/modification was triggered due to the configuration received within the sl-ConfigDedicatedNR; or
1> after receiving the RRCReconfigurationCompleteSidelink message, if the PC5 Relay RLC channel addition/modification was triggered based on the derivation of PC5 Relay RLC channel configuration(s) for end-to-end sidelink DRB(s) as specified in 5.8.9.7.0:
2> if the current configuration contains a PC5 Relay RLC channel with the received sl-RLC-ChannelID or sl-RLC-ChannelID-PC5:
3> reconfigure the sidelink RLC entity in accordance with the received sl-RLC-Config or sl-RLC-ConfigPC5;
3> reconfigure the sidelink MAC entity with a logical channel in accordance with the received sl-MAC-LogicalChannelConfig or sl-MAC-LogicalChannelConfigPC5;
2> else (a PC5 Relay RLC channel with the received sl-RLC-ChannelID or sl-RLC-ChannelID-PC5 was not configured before):
3> establish a sidelink RLC entity in accordance with the received sl-RLC-Config (in sl-ConfigDedicatedNR, or SIB12, or SidelinkPreconfigNR) or sl-RLC-ConfigPC5;
3> configure the sidelink MAC entity with a logical channel in accordance with the received sl-MAC-LogicalChannelConfig or sl-MAC-LogicalChannelConfigPC5.

