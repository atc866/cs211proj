# TS 38.331 v19.3.0 — 5.8.9.11 UE information transfer on sidelink

## 5 Procedures



## 5.8 Sidelink



## 5.8.9 Sidelink RRC procedure



## 5.8.9.11 UE information transfer on sidelink



## 5.8.9.11.1 General

Figure 5.8.9.11.1-1: Sidelink UE information procedure
The purpose of this procedure is to transfer the UE information between a Remote UE and a Relay UE in sidelink. The L2 U2U Remote UE informs its end-to-end QoS information to its connected L2 U2U Relay UE in the UEInformationRequestSidelink message, and the L2 U2U Relay UE delivers the split QoS information of the first-hop to the Remote UE in the UEInformationResponseSidelink message.

## 5.8.9.11.2 Actions related to transmission of the UEInformationRequestSidelink by the UE

For initial information transfer (e.g. for QoS split) or upon change in any of the information in the UEInformationRequestSidelink, the UE shall set the contents of UEInformationRequestSidelink message as follows and include all concerned information, irrespective of trigger condition:
1> if the UE is acting as L2 U2U Remote UE:
2> set sl-E2E-QoS-InfoListPC5 to include the end-to-end QoS profile(s) of the sidelink QoS flow(s) towards the peer L2 U2U Remote UE if configured by the upper layer, and for each entry:
3> set sl-DestinationIdentityRemoteUE to include the associated identity for peer L2 U2U Remote UE;
3> set sl-E2E-SLRB-Index to include the associated end-to-end SLRB configuration index;
3> set sl-QoS-InfoList to include the end-to-end QoS profile(s) of the sidelink QoS flow(s);
2> submit the UEInformationRequestSidelink message to lower layers for transmission.

## 5.8.9.11.3 Actions related to reception of the UEInformationRequestSidelink by the UE

The UE shall perform the following actions upon reception of the UEInformationRequestSidelink:
1> if the UE is acting as L2 U2U Relay UE:
2> perform QoS split based on the sl-QoS-InfoList for each QoS flow to decide the split PDB value for each PC5 hop;
2> set the contents of UEInformationResponseSidelink message as follows:
3> set sl-SplitQoS-InfoListPC5 to include the split PDB value for each QoS flow on the first PC5 hop between L2 U2U Relay UE and L2 U2U Remote UE;
2> submit the UEInformationResponseSidelink message to lower layers for transmission;
2> for each sl-E2E-SLRB-Index value included in the sl-E2E-QoS-InfoListPC5:
3> merge the split per-flow QoS on the second PC5 hop into a per-SLRB level QoS profile;
2> if the UE is in RRC_IDLE or RRC_INACTIVE or out of coverage:
3> derive the PC5 Relay RLC channel configuration on the second PC5 hop based on the per-SLRB level QoS profile of this end-to-end sidelink DRB, as specified in 5.8.9.7.0;
3> (re)configure the SRAP entity to map the end-to-end DRB with PC5 Relay RLC channel, if needed;
2> if the UE is in RRC_CONNECTED:
3> initiate sidelink UE information procedure according to clause 5.8.3.2 to report per-SLRB level QoS.
NOTE 1: It is left to Relay UE implementation on how to split the PDB.
NOTE 2: For a L2 U2U Relay UE, how to merge the split per-flow QoS on the second PC5 hop into a per-SLRB level QoS profile is up to UE implementation.

## 5.8.9.11.4 Actions related to reception of the UEInformationResponseSidelink by the UE

The UE shall perform the following actions upon reception of the UEInformationResponseSidelink:
1> if the UE is in RRC_CONNECTED:
2> initiate sidelink UE information procedure according to clause 5.8.3.2 to report the split QoS profile for the first PC5 hop;
1> else (UE in RRC_IDLE or RRC_INACTIVE or out of coverage):
2> for each sl-E2E-SLRB-Index value included in the sl-E2E-QoS-InfoListPC5 in UEInformationRequestSidelink:
3> merge the split per-flow QoS on the first PC5 hop into a per-SLRB level QoS profile;
3> derive the PC5 Relay RLC channel configuration for the first PC5 hop based on the per-SLRB level QoS profile of this end-to-end sidelink DRB, as specifed in 5.8.9.7.0;
3> (re)configure the SRAP entity to map the end-to-end DRB with PC5 Relay RLC channel, if needed.
NOTE: For a L2 U2U Remote UE in RRC_IDLE or RRC_INACTIVE or out of coverage, how to merge the split per-flow QoS on the first PC5 hop into a per-SLRB level QoS profile is up to UE implementation.

