# TS 38.331 v19.3.0 — 5.8.9.8 Remote UE information

## 5 Procedures



## 5.8 Sidelink



## 5.8.9 Sidelink RRC procedure



## 5.8.9.8 Remote UE information



## 5.8.9.8.1 General

Figure 5.8.9.8.1-1: Remote UE information
This procedure is used by the L2 U2N Remote UE or L2 Intermediate U2N Relay UE in RRC_IDLE/RRC_INACTIVE to inform about the required SIB(s) /posSIB(s), provide Paging related information to the connected parent L2 U2N Relay UE, request the SFN-DFN offset from the connected L2 U2N Relay UE in case of single hop, and trigger L2 U2N Relay UE in RRC_IDLE/RRC_INACTIVE to enter RRC_CONNECTED during indirect path addition/change in MP operation. This procedure is also used by the L2 U2U Remote UE to send end-to-end PC5 connection release/failure related information to L2 U2U Relay UE.
This procedure is used by the L2 U2N Remote UE in RRC_CONNECTED to request the SFN-DFN offset from the connected L2 U2N Relay UE in case of single hop.
NOTE: MIB is not required by a L2 U2N Remote UE.

## 5.8.9.8.2 Actions related to transmission of RemoteUEInformationSidelink message

When L2 U2N remote UE entering RRC_IDLE or RRC_INACTIVE, or upon change in any of the information in the RemoteUEInformationSidelink for L2 U2N Remote UE’s own SIB/posSIB/Paging or SFN-DFN offset request while in RRC_IDLE or RRC_INACTIVE, the L2 U2N Remote UE shall:
1> if the UE has SIB request information to provide (e.g. the UE has not stored a valid version of a SIB, in accordance with clause 5.2.2.2.1, of one or several required SIB(s) in accordance with clause 5.2.2.1 and the requested SIB has not been indicated in RemoteUEInformationSidelink message to the L2 U2N Relay UE before):
2> include sl-RequestedSIB-List in the RemoteUEInformationSidelink to indicate the requested SIB(s);
1> if the UE has not stored a valid version, in accordance with clause 5.2.2.2.1, of one or several posSIB(s) that the UE requires for a positioning operation, and the requested posSIB has not been indicated in RemoteUEInformationSidelink message to the L2 U2N Relay UE before, and the connected L2 U2N relay UE set posSIB-ForwardingSupported to supported:
2> include sl-RequestedPosSIB-List in the RemoteUEInformationSidelink to indicate the requested posSIB(s);
1> if the UE needs the SFN-DFN offset based on the request from upper layers and the connected L2 U2N relay UE set sfn-DFN-OffsetSupported to supported:
2> set sl-SFN-DFN-OffsetRequested to true;
1> if the UE has paging related information to provide (e.g. the UE has not sent sl-PagingInfo-RemoteUE in the RemoteUEInformationSidelink message to the L2 U2N Relay UE before), set sl-PagingInfo-RemoteUE as follows:
2> if the L2 U2N Remote UE is in RRC_IDLE:
3> include ng-5G-S-TMSI in the sl-PagingIdentityRemoteUE;
3> if the UE specific DRX cycle is configured by upper layer, set sl-PagingCycleRemoteUE to the value of UE specific Uu DRX cycle configured by upper layer;
2> else if the L2 U2N Remote UE is in RRC_INACTIVE:
3> include ng-5G-S-TMSI and fullI-RNTI in the sl-PagingIdentityRemoteUE;
3> if the UE specific DRX cycle is configured by upper layer,
4> set sl-PagingCycleRemoteUE to the minimum value of UE specific Uu DRX cycles (configured by upper layer and configured by RRC);
3> else:
4> set sl-PagingCycleRemoteUE to the value of UE specific DRX cycle configured by RRC;
1> submit the RemoteUEInformationSidelink message to lower layers for transmission;
When L2 Intermediate U2N Relay UE receives new or updated SIB/Paging request from one or more child UE(s) according to 5.8.9.8.3, or PC5 link to a Child UE is no longer available (e.g., due to SL RLF), the UE shall:
1> if the UE is in RRC_IDLE or RRC_INACTIVE and there needs to be any variation of the requested SIB list:
2> include sl-RequestedSIB-List in the RemoteUEInformationSidelink to indicate the requested SIB(s);
1> if the UE has received paging related information from Child UE as specified in 5.8.9.8.3:
2> include the updated paging information for Child UE(s) in the sl-PagingInfo-RemoteUE-List;
1> if a Child UE is no longer connected to the L2 Intermediate U2N Relay UE (e.g. due to SL RLF):
2> update sl-PagingInfo-RemoteUE-List to exclude this Child UE;
1> submit the RemoteUEInformationSidelink message to lower layers for transmission;
When entering RRC_CONNECTED, if L2 U2N remote UE or L2 Intermediate U2N Relay UE had sent sl-RequestedSIB-List, sl-RequestedPosSIB-List, and/or sl-PagingInfo-RemoteUE, the L2 U2N Remote UE or L2 Intermediate U2N Relay UE shall:
1> set the sl-RequestedSIB-List to the value release if requested before;
1> set the sl-RequestedPosSIB-List to the value release if requested before;
1> set the sl-PagingInfo-RemoteUE to the value release if sent before;
1> submit the RemoteUEInformationSidelink message to lower layers for transmission;
Upon any change in the need of SFN-DFN offset while in RRC_CONNECTED, the L2 U2N Remote UE shall:
1> if the UE needs the SFN-DFN offset based on the request from upper layers and the connected L2 U2N relay UE set sfn-DFN-OffsetSupported to supported:
2> set sl-SFN-DFN-OffsetRequested to true;
1> submit the RemoteUEInformationSidelink message to lower layers for transmission;
The L2 U2N Remote UE in RRC_CONNECTED shall:
1> if the UE is configured with sl-IndirectPathAddChange set to setup, and not configured with split SRB1 with duplication:
2> include connectionForMP;
2> submit the RemoteUEInformationSidelink message to lower layers for transmission;
The L2 U2U Remote UE shall:
1> upon end-to-end PC5-RRC connection release; or
1> upon end-to-end PC5-RRC connection failure due to T400 expiry or integrity check failure of SL-SRB2 or SL-SRB3:
2> include sl-DestinationIdentityRemoteUE;
2> submit the RemoteUEInformationSidelink message to lower layers for transmission;

## 5.8.9.8.3 Reception of RemoteUEInformationSidelink message by the L2 U2N/U2U Relay UE

The L2 U2N Relay UE in single-hop or the L2 Last U2N Relay UE in multi-hop shall:
1> if the RemoteUEInformationSidelink includes the sl-PagingInfo-RemoteUE/sl-PagingInfo-RemoteUE-List:
2> if the UE is in RRC_CONNECTED on an active BWP with common search space configured including pagingSearchSpace; or
2> if the UE is in RRC_IDLE or RRC_INACTIVE:
3> if the sl-PagingInfo-RemoteUE or sl-PagingInfo-RemoteUE-List is set to setup:
4> monitor the Paging message at the L2 U2N Remote UE's paging occasion calculated according to sl-PagingIdentityRemoteUE and sl-PagingCycleRemoteUE included in sl-PagingInfo-RemoteUE;
3> else (the sl-PagingInfo-RemoteUE or sl-PagingInfo-RemoteUE-List is set to release):
4> stop monitoring the Paging message at the L2 U2N Remote UE's paging occasion;
4> release the received paging information in sl-PagingInfo-RemoteUE;
2> else:
3> if the sl-PagingInfo-RemoteUE or sl-PagingInfo-RemoteUE-List is set to setup:
4> include the received sl-PagingIdentityRemoteUE or sl-PagingIdentityRemoteUEList in SidelinkUEInformationNR message and perform Sidelink UE information transmission in accordance with 5.8.3;
3> else (the sl-PagingInfo-RemoteUE or sl-PagingInfo-RemoteUE-List is set to release):
4> initiate transmission of the SidelinkUEInformationNR message to release the sl-PagingIdentityRemoteUE or sl-PagingIdentityRemoteUEList in SidelinkUEInformationNR message in accordance with 5.8.3;
4> release the received paging information in sl-PagingInfo-RemoteUE or sl-PagingIdentityRemoteUEList;
1> if the RemoteUEInformationSidelink includes the sl-RequestedSIB-List:
2> if the sl-RequestedSIB-List is set to setup:
3> if the L2 U2N Relay UE has not stored a valid version of SIB(s) indicated in sl-RequestedSIB-List:
4> perform acquisition of the system information indicated in sl-RequestedSIB-List in accordance with 5.2.2 or 5.8.9.8.2;
3> perform the Uu message transfer procedure in accordance with 5.8.9.9;
2> if the sl-RequestedSIB-List is set to release:
3> release received SIB request in sl-RequestedSIB-List;
1> if the RemoteUEInformationSidelink includes the sl-RequestedPosSIB-List:
2> if the sl-RequestedPosSIB-List is set to setup:
3> if the L2 U2N Relay UE has not stored a valid version of posSIB(s) indicated in sl-RequestedPosSIB-List:
4> perform acquisition of the positioning system information indicated in sl-RequestedPosSIB-List in accordance with 5.2.2 or 5.8.9.8.2;
3> perform the Uu message transfer procedure in accordance with 5.8.9.9;
2> if the sl-RequestedPosSIB-List is set to release:
3> release received posSIB request in sl-RequestedPosSIB-List.
1> if the RemoteUEInformationSidelink includes the connectionForMP:
2> if the L2 U2N Relay UE is in RRC_IDLE:
3> initiate an RRC connection establishment as specified in 5.3.3;
2> else if the L2 U2N Relay UE is in RRC_INACTIVE:
3> initiate an RRC connection resume as specified in 5.3.13;
If the L2 U2N Relay UE is a L2 Intermediate U2N Relay UE, the UE shall:
1> if the RemoteUEInformationSidelink includes the sl-RequestedSIB-List and the UE is in RRC_IDLE or RRC_INACTIVE:
2> update the list of SIB requests;
2> if the updated SIB request list is different from the one shared with its parent relay UE;
3> trigger the Remote UE information for NR sidelink communication procedure with its parent UE, as specified in 5.8.9.8.2;
1> if the RemoteUEInformationSidelink includes sl-PagingInfo-RemoteUE or sl-PagingInfo-RemoteUE-List:
2> trigger the Remote UE information for NR sidelink communication procedure with its parent UE, as specified in 5.8.9.8.2.
The L2 U2U Relay UE shall:
1> if the RemoteUEInformationSidelink includes the sl-DestinationIdentityRemoteUE:
2> consider the end-to-end PC5 connection release for the end-to-end PC5 connection between the L2 U2U Remote UE and the peer L2 U2U Remote UE identified by sl-DestinationIdentityRemoteUE;
2> initiate the end-to-end PC5 connection failure/release related actions as specified in 5.8.9.3b;

