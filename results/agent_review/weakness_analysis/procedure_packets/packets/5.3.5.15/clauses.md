# TS 38.331 v19.3.0 — 5.3.5.15 L2 U2N or U2U Relay UE configuration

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

## 5.3.5.15 L2 U2N or U2U Relay UE configuration



## 5.3.5.15.1 General

The network configures the L2 U2N or U2U Relay UE with relay operation related configurations. For each connected L2 U2N or U2U Remote UE indicated in sl-L2IdentityRemote, the network provides the configuration parameters used for relaying.
The L2 U2N Relay UE shall:
1> if sl-L2RelayUE-Config is set to setup:
2> if the sl-L2RelayUE-Config contains the sl-RemoteUE-ToReleaseList:
3> perform the L2 U2N Remote UE release as specified in 5.3.5.15.2;
2> if the sl-L2RelayUE-Config contains the sl-RemoteUE-ToAddModList:
3> perform the L2 U2N Remote UE addition/modification as specified in 5.3.5.15.3;
1> else if sl-L2RelayUE-Config is set to release:
2> release the L2 U2N relay operation related configurations.
The L2 U2U Relay UE shall:
1> if sl-L2RelayUE-Config is set to setup:
2> if the sl-L2RelayUE-Config contains the sl-U2U-RemoteUE-ToReleaseList:
3> perform the L2 U2U Remote UE release as specified in 5.3.5.15.2;
2> if the sl-L2RelayUE-Config contains the sl-U2U-RemoteUE-ToAddModList:
3> perform the L2 U2U Remote UE addition/modification as specified in 5.3.5.15.3;
1> else if sl-L2RelayUE-Config is set to release:
2> release the L2 U2U relay operation related configurations.

## 5.3.5.15.2 L2 U2N or U2U Remote UE Release

The L2 U2N Relay UE shall:
1> if the release is triggered by reception of the sl-RemoteUE-ToReleaseList:
2> for each SL-DestinationIdentity value included in the sl-RemoteUE-ToReleaseList:
3> if the current UE has a PC5 RRC connection to a L2 U2N Remote UE with SL-DestinationIdentity:
4> indicate upper layers to trigger PC5 unicast link release.
4> release the configurations associated with the L2 U2N Remote UE and the current UE’s indirectly connected child UEs which are connected via this L2 U2N Remote UE.
The L2 U2U Relay UE shall:
1> if the release is triggered by reception of the sl-U2U-RemoteUE-ToReleaseList:
2> for each SL-DestinationIdentity value included in the sl-U2U-RemoteUE-ToReleaseList:
3> if the current UE has a PC5-RRC connection to a L2 U2U Remote UE with this SL-DestinationIdentity:
4> release the configuration associated with the L2 U2U Remote UE.

## 5.3.5.15.3 L2 U2N or U2U Remote UE Addition/Modification

The L2 U2N Relay UE shall:
1> if no SRAP entity has been established:
2> establish a SRAP entity as specified in TS 38.351 [66];
1> for each sl-L2IdentityRemote value included in the sl-RemoteUE-ToAddModList that is not part of the current UE configuration (L2 U2N Remote UE Addition):
2> configure the parameters to SRAP entity in accordance with the sl-SRAP-ConfigRelay;
2> for each sl-SRAP-ConfigId included in the sl-SRAP-ConfigRelay-ToAddModList that is not part of the current UE configuration (L2 U2N indirectly connected child UE Addition):
3> configure the parameters to SRAP entity in accordance with the sl-SRAP-ConfigRelay-r19;
2> if SRB1 is included in sl-MappingToAddModList, and sl-EgressRLC-ChannelPC5 or sl-EgressRLC-Channel-DL is configured:
3> release SL-RLC1, if established;
3> associate the PC5 Relay RLC channel as indicated by sl-EgressRLC-ChannelPC5 or sl-EgressRLC-Channel-DL with SRB1;
2> else: (i.e. SRB1 is not included in sl-MappingToAddModList, or SRB1 is included in sl-MappingToAddModList, but neither sl-EgressRLC-Channel-DL nor sl-EgressRLC-ChannelPC5 is configured)
3> if SL-RLC1 is not established:
4> apply the default configuration of SL-RLC1 as specified in clause 9.2.4 and associate it with the SRB1;
1> for each sl-L2IdentityRemote value included in the sl-RemoteUE-ToAddModList that is part of the current UE configuration (L2 U2N Remote UE modification):
2> modify the configuration in accordance with the sl-SRAP-ConfigRelay;
2> for each sl-SRAP-ConfigId included in the sl-SRAP-ConfigRelay-ToReleaseList that is part of the current UE configuration (L2 U2N indirectly connected child UE release):
3> release the configuration associated with the L2 U2N indirectly connected child UE;
2> for each sl-SRAP-ConfigId included in the sl-SRAP-ConfigRelay-ToAddModList that is part of the current UE configuration (L2 U2N indirectly connected child UE modification):
3> modify the configuration in accordance with the sl-SRAP-ConfigRelay-r19;
NOTE 1: The network will not configure L2 Intermediate U2N Relay UE’s direct child UE and its indirectly connected child UEs under this direct child UE with SL-RLC1 using both default and with dedicated configurations simultaneously.
The L2 U2U Relay UE shall:
1> if no SRAP entity has been established:
2> establish a SRAP entity as specified in TS 38.351 [66];
1> for each target L2 U2U Remote UE indicated in sl-L2IdentityRemoteUE value included in the sl-U2U-RemoteUE-ToAddModList that is not part of the current UE configuration (target L2 U2U Remote UE Addition):
2> for each source L2 U2U Remote UE indicated in sl-SourceUE-Identity in accordance with one entry of the sl-SourceRemoteUE-ToAddModList:
3> configure the parameters to SRAP entity in accordance with the sl-SRAP-ConfigU2U;
1> for each target L2 U2U Remote UE indicated in sl-L2IdentityRemote value included in the sl-U2U-RemoteUE-ToAddModList that is part of the current UE configuration (target L2 U2U Remote UE modification):
2> for each source L2 U2U Remote UE indicated in sl-SourceUE-Identity included in the sl-SourceRemoteUE-ToReleaseList (source L2 U2U Remote UE Release):
3> release the configuration associated with the source L2 U2U Remote UE;
2> for the source L2 U2U Remote UE indicated in sl-SourceUE-Identity included in the sl-SourceRemoteUE-ToAddModList that is not part of the current UE configuration (source L2 U2U Remote UE Addition):
3> configure the parameters to SRAP entity in accordance with the sl-SRAP-ConfigU2U;
2> for the source L2 U2U Remote UE indicated in sl-SourceUE-Identity included in the sl-SourceRemoteUE-ToAddModList that is part of the current UE configuration (source L2 U2U Remote UE modification):
3> modify the configuration in accordance with the sl-SRAP-ConfigU2U;

