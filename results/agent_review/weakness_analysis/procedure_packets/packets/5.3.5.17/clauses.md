# TS 38.331 v19.3.0 — 5.3.5.17 MP configuration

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

## 5.3.5.17 MP configuration



## 5.3.5.17.1 Introduction

In case of MP, a MP remote UE is configured with one direct path (i.e. MCG) and one indirect path. The MP remote UE connects to network on the direct path using NR Uu, and connects to network on the indirect path via a MP relay UE.
On indirect path, for the hop between the MP remote UE and the MP relay UE, when the MP remote UE connects to a L2 U2N Relay UE, i.e. the MP remote UE is acting as a L2 U2N Remote UE, the network provides the configuration of SL indirect path to the MP remote UE and the L2 U2N Relay UE as specified in 5.3.5.17.2; when the MP remote UE connects to one or more N3C relay UE(s) using non-3GPP connection, the network provides the configuration of N3C indirect path to the MP remote UE and the N3C relay UE as specified in 5.3.5.17.3.

## 5.3.5.17.2 Configuration of SL indirect path



## 5.3.5.17.2.1 General

For SL indirect path:
- the L2 U2N Remote UE is provided with sidelink dedicated configuration as specified in 5.3.5.14, L2 U2N Remote UE configuration as specified in 5.3.5.16, and SL indirect path specific configuration as specified in 5.3.5.17.2.2;
- the L2 U2N Relay UE is provided with sidelink dedicated configuration as specified in 5.3.5.14, L2 U2N Relay UE configuration as specified in 5.3.5.15, as well as Uu Relay RLC channel configuration as specified in 5.3.5.5.12 and 5.3.5.5.13.

## 5.3.5.17.2.2 SL indirect path specific configuration

The L2 U2N Remote UE shall:
1> if sl-IndirectPathAddChange is set to setup:
2> if the sl-IndirectPathMaintain is included in reconfigurationWithSync:
3> consider the source L2 U2N Relay UE to be the L2 U2N Relay UE on indirect path in MP operation;
2> else:
3> consider the UE indicated by the sl-IndirectPathRelayUE-Identity to be the (target) L2 U2N Relay UE and indicate to upper layer to trigger the PC5 unicast link establishment with the L2 U2N Relay UE;
3> start timer T421 for the corresponding L2 U2N Relay UE with the timer value set to T421;
3> if reconfigurationWithSync is not included in the same RRCReconfiguration message:
4> indicate to upper layer (to trigger the PC5 unicast link release) with the source L2 U2N Relay UE in case of SL indirect path change (i.e. a new L2 U2N Relay UE is indicated via sl-IndirectPathRelayUE-Identity);
1> else if sl-IndirectPathAddChange is set to release:
2> consider the SL indirect path is released and release the corresponding configurations;
2> indicate to upper layer (to trigger the PC5 unicast link release) with the L2 U2N Relay UE.
NOTE: The MP direct path addition is realized by indirect-to-direct path switch procedure (i.e. ReconfigurationWithSync included in RRCReconfiguration message), where sl-IndirectPathAddChange is set to setup in RRCReconfiguration message.

## 5.3.5.17.2.3 T421 expiry (Indirect path addition/change failure)

The L2 U2N Remote UE shall:
1> if T421 expires; or
1> if the (target) L2 U2N Relay UE (i.e., the UE indicated by sl-IndirectPathRelayUE-Identity in the received sl-IndirectPathAddChange) changes its serving cell to a different cell from the target cell (i.e. the cell indicated by sl-IndirectPathCellIdentity in the received sl-IndirectPathAddChange) during path addition or change:
2> if MCG transmission is not suspended:
3> initiate the indirect path failure information procedure as specified in clause 5.7.3c to report SL indirect path addition/change failure;
2> else:
3> initiate the connection re-establishment procedure as specified in clause 5.3.7;

## 5.3.5.17.3 Configuration of N3C indirect path



## 5.3.5.17.3.1 General

For N3C indirect path,
- the N3C remote UE is provided with N3C indirect path configuration including relay UE identification as specified in 5.3.5.17.3.2;
- the N3C relay UE is provided with N3C indirect path configuration including bearer mapping configurations as specified in 5.3.5.17.3.4, as well as Uu Relay RLC channel configuration as specified in 5.3.5.5.12 and 5.3.5.5.13.
NOTE: The data transmission/reception between the N3C remote UE and the N3C relay UE via the non-3GPP connection is outside the scope of 3GPP.

## 5.3.5.17.3.2 N3C remote UE configuration

The N3C remote UE shall:
1> if n3c-IndirectPathAddChange is set to setup:
2> consider the non-3GPP connection with the relay UE indicated by the n3c-RelayIdentification to be used for the N3C indirect path;
2> consider the source non-3GPP connection is not to be used in case of N3C indirect path change (i.e. a new relay UE is indicated by the n3c-RelayIdentification);
1> else if n3c-IndirectPathAddChange is set to release:
2> consider the indirect path is not to be used and release the corresponding configuration:
1> if n3c-ExtIndirectPathAddChange is set to setup:
2> consider the configured N3C relay UE(s) is(are) released;
2> consider the relay UE(s) indicated by the n3c-ExtIndirectPathAddChange to be used for the N3C indirect path;
1> if n3c-ExtIndirectPathAddChange is set to release:
2> consider the indirect path is not to be used and release the corresponding configuration.

## 5.3.5.17.3.2a N3C Indirect path addition/change failure

The N3C remote UE shall:
1> if N3C Indirect path addition/change failure is detected:
2> if MCG transmission is not suspended:
3> initiate the indirect path failure information procedure as specified in clause 5.7.3c to report N3C indirect path addition/change failure;
2> else:
3> initiate the connection re-establishment procedure as specified in clause 5.3.7;
NOTE: How to detect N3C Indirect path addition/change failure is up to UE implementation.

## 5.3.5.17.3.3 N3C relay UE configuration

The N3C relay UE shall:
1> if n3c-IndirectPathConfigRelay is set to setup:
2> if n3c-MappingToReleaseList is included:
3> perform N3C bearer mapping release as specified in 5.3.5.17.3.4.1;
2> if n3c-MappingToAddModList is included:
3> perform N3C bearer mapping addition/modification as specified in 5.3.5.17.3.4.2;
1> else if n3c-IndirectPathConfigRelay is set to release:
2> consider the indirect path with the remote UE is released and release the corresponding configuration.

## 5.3.5.17.3.4 Bearer mapping management on N3C indirect path



## 5.3.5.17.3.4.1 Bearer mapping release

The UE shall:
1> if the release is triggered by reception of n3c-IndirectPathConfigRelay set to release:
2> for all configured SL-RemoteUE-RB-Identity value:
3> release n3c-RLC-ChannelUu and n3c-RemoteUE-RB-Identity;
1> else if the release is triggered by reception of the n3c-MappingToReleaseList:
2> for each SL-RemoteUE-RB-Identity value included in n3c-MappingToReleaseList:
3> release the corresponding n3c-RLC-ChannelUu and n3c-RemoteUE-RB-Identity;

## 5.3.5.17.3.4.2 Bearer mapping addition and modification

The UE shall:
1> for each n3c-RemoteUE-RB-Identity value included in the n3c-MappingToAddModList that is not part of the current UE configuration:
2> associate the remote UE's RB indicated in n3c-RemoteUE-RB-Identity to the Uu Relay RLC channel indicated in n3c-RLC-ChannelUu;
1> for the n3c-RemoteUE-RB-Identity value included in the n3c-MappingToAddModList that is part of the current UE configuration:
2> update the associated Uu Relay RLC channel to the one indicated in n3c-RLC-ChannelUu.

