# TS 38.331 v19.3.0 — 5.3.5.16 L2 U2N or U2U Remote UE configuration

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

## 5.3.5.16 L2 U2N or U2U Remote UE configuration

The network configures the L2 U2N or U2U Remote UE with relay operation related configurations, e.g. SRAP configuration.
The L2 U2N Remote UE shall:
1> if sl-L2RemoteUE-Config is set to setup or received from RRCSetup message:
2> if the sl-L2RemoteUE-Config contains the sl-SRAP-ConfigRemote:
3> if no SRAP entity has been established:
4> establish a SRAP entity as specified in TS 38.351 [66];
3> configure the parameters to SRAP entity in accordance with the sl-SRAP-ConfigRemote;
3> if SRB1 is included in sl-MappingToAddModList, and sl-EgressRLC-ChannelPC5 is configured:
4> release SL-RLC1, if established;
4> associate the PC5 Relay RLC channel as indicated by sl-EgressRLC-ChannelPC5 with SRB1;
3> else: (i.e. SRB1 is not included in sl-MappingToAddModList, or SRB1 is included in sl-MappingToAddModList, but sl-EgressRLC-ChannelPC5 is not configured)
4> if SL-RLC1 is not established:
5> apply the default configuration of SL-RLC1 as specified in clause 9.2.4 and associate it with the SRB1;
2> if the sl-L2RemoteUE-Config contains the sl-UEIdentityRemote:
3> use the value of the sl-UEIdentityRemote as the C-RNTI in the PCell.
1> else if sl-L2RemoteUE-Config is set to release:
2> release the L2 U2N relay operation related configurations.
The L2 U2U Remote UE shall:
1> if sl-L2RemoteUE-Config is set to setup:
2> if the sl-L2RemoteUE-Config contains the sl-U2U-RelayUE-ToReleaseList:
3> perform the L2 U2U Relay UE release as specified in 5.3.5.16.1;
2> if the sl-L2RemoteUE-Config contains the sl-U2U-RelayUE-ToAddModList:
3> perform the L2 U2U Relay UE addition/modification as specified in 5.3.5.16.2;
1> else if sl-L2RemoteUE-Config is set to release:
2> release the L2 U2U relay operation related configurations.

## 5.3.5.16.1 L2 U2U Relay UE Release

The L2 U2U Remote UE shall:
1> if the release is triggered by reception of the sl-U2U-RelayUE-ToReleaseList:
2> for each SL-DestinationIdentity value included in the sl-U2U-RelayUE-ToReleaseList:
3> release the configuration associated with the L2 U2U Relay UE.

## 5.3.5.16.2 L2 U2U Relay UE Addition/Modification

The L2 U2U Remote UE shall:
1> if no SRAP entity has been established:
2> establish a SRAP entity as specified in TS 38.351 [66];
1> for each L2 U2U Relay UE indicated in sl-L2IdentityRelay value included in the sl-U2U-RelayUE-ToAddModList that is not part of the current UE configuration (L2 U2U Relay UE Addition):
2> for target L2 U2U Remote UE indicated in sl-TargetUE-Identity in accordance with one entry of the SL-PeerRemoteUE-ToAddModList:
3> configure the parameters to SRAP entity in accordance with the sl-SRAP-ConfigU2U;
1> for each L2 U2U Relay UE indicated in sl-L2IdentityRelay value included in the sl-U2U-RelayUE-ToAddModList that is part of the current UE configuration (L2 U2U Relay UE modification):
2> for each SL-DestinationIdentity value included in the sl-TargetRemoteUE-ToReleaseList (target L2 U2U Remote UE Release):
3> release the configuration associated with the peer target L2 U2U Remote UE;
2> for the target L2 U2U Remote UE indicated in sl-TargetUE-Identity included in the sl-TargetRemoteUE-ToAddModList that is not part of the current UE configuration (target L2 U2U Remote UE Addition):
3> configure the parameters to SRAP entity in accordance with the sl-SRAP-ConfigU2U;
2> for the target L2 U2U Remote UE indicated in sl-TargetUE-Identity included in the sl-TargetRemoteUE-ToAddModList that is part of the current UE configuration (target L2 U2U Remote UE modification):
3> modify the configuration in accordance with the sl-SRAP-ConfigU2U;

