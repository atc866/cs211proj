# TS 38.331 v19.3.0 — 5.8.9.1 Sidelink RRC reconfiguration

## 5 Procedures



## 5.8 Sidelink



## 5.8.9 Sidelink RRC procedure



## 5.8.9.1 Sidelink RRC reconfiguration



## 5.8.9.1.1 General

Figure 5.8.9.1.1-1: Sidelink RRC reconfiguration, successful
Figure 5.8.9.1.1-2: Sidelink RRC reconfiguration, failure
The purpose of this procedure is to modify a PC5-RRC connection, e.g. to establish/modify/release sidelink DRBs or additional sidelink RLC bearer or PC5 Relay RLC channels, to add/release sidelink carrier, to (re-)configure NR sidelink measurement and reporting, to (re-)configure sidelink CSI reference signal resources, to (re)configure CSI reporting latency bound, to (re)configure sidelink DRX, to (re-)configure the latency bound of SL Inter-UE coordination report, and to indicate the SFN-DFN offset in case of single hop.
The UE may initiate the sidelink RRC reconfiguration procedure and perform the operation in clause 5.8.9.1.2 on the corresponding PC5-RRC connection in following cases:
- the release of sidelink DRBs associated with the peer UE, or peer L2 U2U Remote UE in case of L2 U2U Relay operation, as specified in clause 5.8.9.1a.1;
- the establishment of sidelink DRBs associated with the peer UE, or peer L2 U2U Remote UE in case of L2 U2U Relay operation, as specified in clause 5.8.9.1a.2;
- the modification for the parameters included in SLRB-Config of sidelink DRBs associated with the peer UE, or peer L2 U2U Remote UE in case of L2 U2U Relay operation, as specified in clause 5.8.9.1a.2;
- the release of additional sidelink RLC bearer associated with the peer UE, as specified in clause 5.8.9.1a.5;
- the establishment of additional sidelink RLC bearer associated with the peer UE, as specified in clause 5.8.9.1a.6;
- the modification for the parameters included in SL-RLC-BearerConfig of additional sidelink RLC bearer associated with the peer UE, as specified in clause 5.8.9.1a.6;
- the release of PC5 Relay RLC channels for L2 U2N/U2U Relay UE and Remote UE, as specified in clause 5.8.9.7.1;
- the establishment of PC5 Relay RLC channels for L2 U2N/U2U Relay UE and Remote UE, as specified in clause 5.8.9.7.2;
- the modification for the parameters included in SL-RLC-ChannelConfigPC5 of PC5 Relay RLC channels for L2 U2N/U2U Relay UE and Remote UE, as specified in clause 5.8.9.7.2;
- the release of sidelink carrier associated with the peer UE, as specified in clause 5.8.9.1b.1;
- the addition of sidelink carrier associated with the peer UE, as specified in clause 5.8.9.1b.2;
- the (re-)configuration of the peer UE to perform NR sidelink measurement and report.
- the (re-)configuration of the sidelink CSI reference signal resources and CSI reporting latency bound;
- the (re-)configuration of the peer UE to perform sidelink DRX;
- the (re-)configuration of the latency bound of SL Inter-UE coordination report;
- the (re-)configuration of the local UE ID pair for L2 U2U Remote UE and its peer L2 U2U Remote UE by L2 U2U Relay UE.
- the response to the request in a RemoteUEInformationSidelink message for the SFN-DFN offset from the L2 U2N Remote UE in case of single hop;
- the change in the value of the SFN-DFN offset at the L2 U2N Relay UE.
NOTE: It is up to L2 U2N Relay UE implementation to determine when the SFN-DFN offset has changed in value to a degree requiring an update to be sent to the L2 U2N Remote UE.
In RRC_CONNECTED, the UE applies the NR sidelink communications parameters provided in RRCReconfiguration (if any). In RRC_IDLE or RRC_INACTIVE, the UE applies the NR sidelink communications parameters provided in system information (if any). For other cases, UEs apply the NR sidelink communications parameters provided in SidelinkPreconfigNR (if any). When UE performs state transition between above three cases, the UE applies the NR sidelink communications parameters provided in the new state, after acquisition of the new configurations. Before acquisition of the new configurations, UE continues applying the NR sidelink communications parameters provided in the old state.

## 5.8.9.1.2 Actions related to transmission of RRCReconfigurationSidelink message

The UE shall set the contents of RRCReconfigurationSidelink message as follows:
1> for each sidelink DRB that is to be released, according to clause 5.8.9.1a.1.1, due to configuration by sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR, by upper layers, or due to end-to-end sidelink DRB release:
2> set the entry included in the slrb-ConfigToReleaseList corresponding to the sidelink DRB;
1> for each sidelink DRB that is to be established or modified, according to clause 5.8.9.1a.2.1, due to receiving sl-ConfigDedicatedNR, SIB12 or SidelinkPreconfigNR:
2> if the sidelink DRB is a per-hop sidelink DRB (i.e. the UE is performing NR sidelink communication with a peer UE without via a L2 U2U Relay UE):
3> if a sidelink DRB is to be established:
4> assign a new logical channel identity for the logical channel to be associated with the sidelink DRB and set sl-MAC-LogicalChannelConfigPC5 in the SLRB-Config to include the new logical channel identity;
3> set the SLRB-Config included in the slrb-ConfigToAddModList, according to the received sl-RadioBearerConfig and sl-RLC-BearerConfig corresponding to the sidelink DRB;
2> else if the sidelink DRB is an end-to-end sidelink DRB (i.e. the UE is acting as a L2 U2U Remote UE, and configure peer L2 U2U Remote UE with end-to-end SDAP and PDCP):
3> set the SLRB-Config (excluding sl-RLC-ConfigPC5 and sl-MAC-LogicalChannelConfigPC5) included in the slrb-ConfigToAddModList, according to the received sl-RadioBearerConfig corresponding to the sidelink DRB;
1> for each additional sidelink RLC bearer that is to be released, according to clause 5.8.9.1a.5.1, due to configuration by sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR or by upper layers:
2> set the entry included in the sl-RLC-BearerToReleaseList corresponding to the additional sidelink RLC bearer;
1> for each additional sidelink RLC bearer that is to be established or modified, according to clause 5.8.9.1a.6.1, due to receiving sl-ConfigDedicatedNR, SIB12 or SidelinkPreconfigNR:
2> if an additional sidelink RLC bearer is to be established:
3> assign a new logical channel identity for the logical channel to be associated with the additional sidelink RLC bearer and set sl-MAC-LogicalChannelConfigPC5 in the SL-RLC-BearerConfig to include the new logical channel identity;
2> set the SL-RLC-BearerConfig included in the sl-RLC-BearerToAddModList, according to the received sl-RadioBearerConfig and sl-RLC-BearerConfig corresponding to the additional sidelink RLC bearer;
1> for each carrier that is to be released, according to clause 5.8.9.1b.1.1:
2> include the corresponding sidelink carrier in the sl-CarrierToReleaseList;
1> for each carrier that is to be added, according to clause 5.8.9.1b.2.1:
2> include the corresponding sidelink carrier in the sl-CarrierToAddModList;
1> set the sl-MeasConfig as follows:
2> If the frequency used for NR sidelink communication is included in sl-FreqInfoToAddModList/sl-FreqInfoToAddModListExt in sl-ConfigDedicatedNR within RRCReconfiguration message or included in sl-ConfigCommonNR within SIB12:
3> if UE is in RRC_CONNECTED:
4> set the sl-MeasConfig according to stored NR sidelink measurement configuration information for this destination;
3> if UE is in RRC_IDLE or RRC_INACTIVE:
4> set the sl-MeasConfig according to stored NR sidelink measurement configuration received from SIB12;
2> else:
3> set the sl-MeasConfig according to the sl-MeasPreConfig in SidelinkPreconfigNR;
1> set the sl-LatencyBoundIUC-Report;
1> start timer T400 for the destination;
1> set the sl-CSI-RS-Config;
1> set the sl-LatencyBoundCSI-Report;
1> set the sl-ResetConfig;
NOTE 1: Whether/how to set the parameters included in sl-LatencyBoundIUC-Report, sl-CSI-RS-Config, sl-LatencyBoundCSI-Report and sl-ResetConfig is up to UE implementation.
1> set the sl-DRX-ConfigUC-PC5 as follows:
2> If the frequency used for NR sidelink communication is included in sl-FreqInfoToAddModList/sl-FreqInfoToAddModListExt in sl-ConfigDedicatedNR within RRCReconfiguration message or included in sl-ConfigCommonNR within SIB12:
3> if UE is in RRC_CONNECTED and if sl-ScheduledConfig is included in sl-ConfigDedicatedNR within RRCReconfiguration:
4> set the sl-DRX-ConfigUC-PC5 according to stored NR sidelink DRX configuration information for this destination;
NOTE 2: If UE is in RRC_IDLE or in RRC_INACTIVE or out of coverage, or in RRC_CONNECTED and sl-UE-SelectedConfig is included in sl-ConfigDedicatedNR within RRCReconfiguration, it is up to UE implementation to set the sl-DRX-ConfigUC-PC5.
1> for each PC5 Relay RLC channel that is to be released due to configuration by sl-ConfigDedicatedNR:
2> set the SL-RLC-ChannelID corresponding to the PC5 Relay RLC channel in the sl-RLC-ChannelToReleaseListPC5;
1> for each PC5 Relay RLC channel that is to be established or modified due to receiving sl-ConfigDedicatedNR:
2> if a PC5 Relay RLC channel is to be established:
3> assign a new logical channel identity for the logical channel to be associated with the PC5 Relay RLC channel and set sl-MAC-LogicalChannelConfigPC5 in the SL-RLC-ChannelConfigPC5 to include the new logical channel identity;
2> set the SL-RLC-ChannelConfigPC5 included in the sl-RLC-ChannelToAddModListPC5 according to the received SL-RLC-ChannelConfig corresponding to the PC5 Relay RLC channel, including setting sl-RLC-ChannelID-PC5 to the same value of sl-RLC-ChannelID received in SL-RLC-ChannelConfig;
1> if the UE is operating as a L2 U2N Relay UE:
2> if the destination UE is a L2 U2N Remote UE that requested the SFN-DFN offset in a previous RemoteUEInformationSidelink message:
3> if the SFN-DFN offset has changed since a previous transmission of the RRCReconfigurationSidelink message, or no previous transmission of the RRCReconfigurationSidelink message has occurred since the reception of the RemoteUEInformationSidelink message:
4> set the sl-SFN-DFN-Offset according to the relation between the SFN timeline of the PCell and the DFN timeline;
1> if the UE is acting as L2 U2U Relay UE, and if the procedure is initiated to configure local ID pair to a connected L2 U2U Remote UE:
2> if the local ID pair is to be assigned or modified for an end-to-end PC5 connection, and if the per-hop PC5-RRC connection with this L2 U2U Remote UE and the per-hop PC5-RRC connection with its peer L2 U2U Remote UE are successfully established:
3> include an entry in sl-LocalID-PairList, and set the fields as below:
4> set sl-RemoteUE-L2Identity to the source L2 ID of this L2 U2U Remote UE, and set sl-RemoteUE-LocalIdentity to include the new local UE ID assigned to this L2 U2U Remote UE, in the SL-SRAP-ConfigPC5;
4> set sl-PeerRemoteUE-L2Identity to the source L2 ID of the peer L2 U2U Remote UE, and set sl-PeerRemoteUE-LocalIdentity to include the new local UE ID assigned to the peer L2 U2U Remote UE, in the SL-SRAP-ConfigPC5;
1> if the UE is acting as L2 U2U Remote UE (i.e. Tx UE) and is in RRC_IDLE or in RRC_INACTIVE or out of coverage, and the procedure is initiated to release the first hop PC5 Relay RLC channel of an end-to-end sidelink DRB to the connected L2 U2U Relay UE (i.e. Rx UE) according to clause 5.8.9.7.1; or
1> if the UE is acting as L2 U2U Relay UE (i.e. Tx UE) and is in RRC_IDLE or in RRC_INACTIVE or out of coverage, and the procedure is initiated to release the second hop PC5 Relay RLC channel of an end-to-end sidelink DRB to the connected L2 U2U Remote UE (i.e. Rx UE) according to clause 5.8.9.7.1:
2> set the SL-RLC-ChannelID corresponding to the PC5 Relay RLC channel in the sl-RLC-ChannelToReleaseListPC5;
1> if the UE is acting as L2 U2U Remote UE (i.e. Tx UE) and is in RRC_IDLE or in RRC_INACTIVE or out of coverage, and if the procedure is initiated to add/modify the first hop PC5 Relay RLC channel of an end-to-end sidelink DRB to the connected L2 U2U Relay UE (i.e. Rx UE), based on configuration in SIB12 or SidelinkPreconfigNR; or
1> if the UE is acting as L2 U2U Relay UE (i.e. Tx UE) and is in RRC_IDLE or in RRC_INACTIVE or out of coverage, and if the procedure is initiated to add/modify the second hop PC5 Relay RLC channel to the connected L2 U2U Remote UE (i.e. Rx UE) based on configuration in SIB12 or SidelinkPreconfigNR:
2> if a PC5 Relay RLC channel is to be established:
3> assign a new RLC channel ID and set sl-RLC-ChannelID-PC5 in the SL-RLC-ChannelConfigPC5 to include the new RLC channel ID;
3> assign a new logical channel identity for the logical channel to be associated with the PC5 Relay RLC channel and set sl-MAC-LogicalChannelConfigPC5 in the SL-RLC-ChannelConfigPC5 to include the new logical channel identity;
2> if the UE is in RRC_IDLE or in RRC_INACTIVE:
3> set the SL-RLC-ChannelConfigPC5 included in the sl-RLC-ChannelToAddModListPC5 according to the SL-RLC-BearerConfig derived based on the per-hop QoS of the end-to-end SLRB according to sl-RLC-BearerConfigList in SIB12;
2> else if the UE is out of coverage:
3> set the SL-RLC-ChannelConfigPC5 included in the sl-RLC-ChannelToAddModListPC5 according to the SL-RLC-BearerConfig derived based on the per-hop QoS of the end-to-end SLRB according to sl-RLC-BearerPreConfigList in SidelinkPreconfigNR.
NOTE 3: Void.
The UE shall submit the RRCReconfigurationSidelink message to lower layers for transmission.

## 5.8.9.1.3 Reception of an RRCReconfigurationSidelink by the UE

The UE shall perform the following actions upon reception of the RRCReconfigurationSidelink:
1> if the RRCReconfigurationSidelink includes the sl-ResetConfig:
2> perform the sidelink reset configuration procedure as specified in 5.8.9.1.10;
1> if the RRCReconfigurationSidelink includes the slrb-ConfigToReleaseList:
2> for each entry value included in the slrb-ConfigToReleaseList that is part of the current UE sidelink configuration;
3> perform the sidelink DRB release procedure, according to clause 5.8.9.1a.1;
1> if the RRCReconfigurationSidelink includes the slrb-ConfigToAddModList:
2> for each slrb-PC5-ConfigIndex value included in the slrb-ConfigToAddModList that is not part of the current UE sidelink configuration:
3> if sl-MappedQoS-FlowsToAddList is included:
4> apply the SL-PQFI included in sl-MappedQoS-FlowsToAddList;
3> perform the sidelink DRB addition procedure, according to clause 5.8.9.1a.2;
2> for each slrb-PC5-ConfigIndex value included in the slrb-ConfigToAddModList that is part of the current UE sidelink configuration:
3> if sl-MappedQoS-FlowsToAddList is included:
4> add the SL-PQFI included in sl-MappedQoS-FlowsToAddList to the corresponding sidelink DRB;
3> if sl-MappedQoS-FlowsToReleaseList is included:
4> remove the SL-PQFI included in sl-MappedQoS-FlowsToReleaseList from the corresponding sidelink DRB;
3> if the sidelink DRB release conditions as described in clause 5.8.9.1a.1.1 are met:
4> perform the sidelink DRB release procedure according to clause 5.8.9.1a.1.2;
3> else if the sidelink DRB modification conditions as described in clause 5.8.9.1a.2.1 are met:
4> perform the sidelink DRB modification procedure according to clause 5.8.9.1a.2.2;
1> if the RRCReconfigurationSidelink includes the sl-RLC-BearerToReleaseList:
2> for each entry value included in the sl-RLC-BearerToReleaseList that is part of the current UE sidelink configuration;
3> perform the additional sidelink RLC bearer release procedure, according to clause 5.8.9.1a.5;
1> if the RRCReconfigurationSidelink includes the sl-RLC-BearerToAddModList:
2> for each SL-RLC-BearerConfigIndex value included in the sl-RLC-BearerToAddModList that is not part of the current UE sidelink configuration:
3> perform the additional sidelink RLC bearer addition procedure, according to clause 5.8.9.1a.6;
2> for each SL-RLC-BearerConfigIndex value included in the sl-RLC-BearerToAddModList that is part of the current UE sidelink configuration:
3> perform the additional sidelink RLC bearer modification procedure, according to clause 5.8.9.1a.6;
1> if the RRCReconfigurationSidelink includes the sl-CarrierToReleaseList:
2> for each entry value included in the sl-CarrierToReleaseList that is part of the current UE sidelink configuration;
3> perform the sidelink carrier release procedure, according to clause 5.8.9.1b.1;
1> if the RRCReconfigurationSidelink includes the sl-CarrierToAddModList:
2> for each sl-CarrierId value included in the sl-CarrierToAddModList that is not part of the current UE sidelink configuration:
3> perform the sidelink carrier addition procedure, according to clause 5.8.9.1b.2;
1> if the RRCReconfigurationSidelink message includes the sl-MeasConfig:
2> perform the sidelink measurement configuration procedure as specified in 5.8.10;
1> if the RRCReconfigurationSidelink message includes the sl-CSI-RS-Config:
2> apply the sidelink CSI-RS configuration;
1> if the RRCReconfigurationSidelink message includes the sl-LatencyBoundCSI-Report:
2> apply the configured sidelink CSI report latency bound;
1> if the RRCReconfigurationSidelink includes the sl-RLC-ChannelToReleaseListPC5:
2> for each SL-RLC-ChannelID value included in the sl-RLC-ChannelToReleaseListPC5 that is part of the current UE sidelink configuration;
3> perform the PC5 Relay RLC channel release procedure, according to clause 5.8.9.7.1;
1> if the RRCReconfigurationSidelink includes the sl-RLC-ChannelToAddModListPC5:
2> for each sl-RLC-ChannelID-PC5 value included in the sl-RLC-ChannelToAddModListPC5 that is not part of the current UE sidelink configuration:
3> perform the PC5 Relay RLC channel addition procedure, according to clause 5.8.9.7.2;
2> for each sl-RLC-ChannelID-PC5 value included in the sl-RLC-ChannelToAddModListPC5 that is part of the current UE sidelink configuration:
3> perform the PC5 Relay RLC channel modification procedure according to clause 5.8.9.7.2;
1> if the RRCReconfigurationSidelink message includes the sl-DRX-ConfigUC-PC5; and
1> if the UE accepts the sl-DRX-ConfigUC-PC5:
2> configure lower layers to perform sidelink DRX operation according to sl-DRX-ConfigUC-PC5 for the associated destination as defined in TS 38.321 [3];
1> if the RRCReconfigurationSidelink message includes the sl-LatencyBoundIUC-Report:
2> apply the configured sidelink IUC report latency bound;
1> if the RRCReconfigurationSidelink message includes the sl-LocalID-PairList:
2> configure SRAP entity to perform NR sidelink L2 U2U relay operation accordingly for the end-to-end PC5 connection with the peer L2 U2U Remote UE as defined in TS 38.351 [65];
1> if the UE is unable to comply with (part of) the configuration included in the RRCReconfigurationSidelink (i.e. sidelink RRC reconfiguration failure):
2> continue using the configuration used prior to the reception of the RRCReconfigurationSidelink message;
2> set the content of the RRCReconfigurationFailureSidelink message;
3> submit the RRCReconfigurationFailureSidelink message to lower layers for transmission;
1> if the RRCReconfigurationSidelink message includes the sl-SFN-DFN-Offset:
2> if the sl-SFN-DFN-Offset is set to setup:
3> apply the configured SFN-DFN time offset;
2> if the sl-SFN-DFN-Offset is set to release:
3> release the received sl-SFN-DFN-Offset;
1> else:
2> set the content of the RRCReconfigurationCompleteSidelink message;
3> if the UE rejects the sidelink DRX configuration sl-DRX-ConfigUC-PC5 received from the peer UE:
4> include the sl-DRX-ConfigReject in the RRCReconfigurationCompleteSidelink message;
4> consider no sidelink DRX to be applied for the corresponding sidelink unicast communication;
3> submit the RRCReconfigurationCompleteSidelink message to lower layers for transmission;
NOTE 1: When the same logical channel is configured with different RLC mode by another UE, the UE handles the case as sidelink RRC reconfiguration failure.
NOTE 2: It is up to the UE implementation whether or not to indicate the rejection to the peer UE for a received sidelink DRX configuration.
NOTE 3: When UE transmits SL-PRS in dedicated SL-PRS resource pool, the sidelink DRX configuration is not applied.

## 5.8.9.1.4 Void



## 5.8.9.1.5 Void



## 5.8.9.1.6 Void



## 5.8.9.1.7 Void



## 5.8.9.1.8 Reception of an RRCReconfigurationFailureSidelink by the UE

The UE shall perform the following actions upon reception of the RRCReconfigurationFailureSidelink:
1> stop timer T400 for the destination, if running;
1> continue using the configuration used prior to corresponding RRCReconfigurationSidelink message;
1> if UE is in RRC_CONNECTED:
2> perform the sidelink UE information for NR sidelink communication procedure, as specified in 5.8.3.3 or clause 5.10.15 in TS 36.331 [10];

## 5.8.9.1.9 Reception of an RRCReconfigurationCompleteSidelink by the UE

The UE shall perform the following actions upon reception of the RRCReconfigurationCompleteSidelink:
1> stop timer T400 for the destination, if running;
1> consider the configurations in the corresponding RRCReconfigurationSidelink message to be applied.
2> if the RRCReconfigurationCompleteSidelink message includes the sl-DRX-ConfigReject:
3> consider no sidelink DRX to be applied for the corresponding sidelink unicast communication.

## 5.8.9.1.10 Sidelink reset configuration

The UE shall:
1> release/clear current sidelink radio configuration of this destination received in the RRCReconfigurationSidelink;
1> release the sidelink DRBs of this destination, in according to clause 5.8.9.1a.1;
1> release the additional sidelink RLC bearer of this destination, if configured, in according to clause 5.8.9.1a.5;
1> reset the sidelink specific MAC of this destination, except for end-to-end PC5 connection in L2 U2U Relay operation.
NOTE 1: Sidelink radio configuration is not just the resource configuration but may include other configurations included in the RRCReconfigurationSidelink message except the sidelink DRBs of this destination.
NOTE 2: After the sidelink DRB release procedure, UE may perform the sidelink DRB addition according to the current sidelink configuration of this destination, received in sl-ConfigDedicatedNR, SIB12 and SidelinkPreconfigNR, according to clause 5.8.9.1a.2.

