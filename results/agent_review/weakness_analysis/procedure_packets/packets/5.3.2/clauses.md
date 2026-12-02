# TS 38.331 v19.3.0 — 5.3.2 Paging

## 5 Procedures



## 5.3 Connection control



## 5.3.2 Paging



## 5.3.2.1 General

Figure 5.3.2.1-1: Paging
The purpose of this procedure is:
- to transmit paging information to a UE in RRC_IDLE or RRC_INACTIVE.
- to transmit paging information for a L2 U2N Remote UE in RRC_IDLE or RRC_INACTIVE to its serving L2 U2N Relay UE in any RRC state.

## 5.3.2.2 Initiation

The network initiates the paging procedure by transmitting the Paging message at the UE's paging occasion as specified in TS 38.304 [20]. The network may address multiple UEs within a Paging message by including one PagingRecord for each UE. The network may also include one or multiple TMGI(s) in the Paging message to page UEs for specific MBS multicast session(s).

## 5.3.2.3 Reception of the Paging message by the UE or PagingRecord by the L2 U2N Remote UE

Upon receiving the Paging message by the UE or receiving PagingRecord from its connected parent L2 U2N Relay UE by a L2 U2N Remote UE, the UE shall:
1> if in RRC_IDLE, for each of the PagingRecord, if any, included in the Paging message, or
1> if in RRC_IDLE, for the PagingRecord, if any, included in the UuMessageTransferSidelink message received from the connected parent L2 U2N Relay UE:
2> if the ue-Identity included in the PagingRecord matches the UE identity allocated by upper layers:
3> if upper layers indicate the support of paging cause:
4> forward the ue-Identity, accessType (if present) and paging cause (if determined) to the upper layers;
3> else:
4> forward the ue-Identity and accessType (if present) to the upper layers;
NOTE 1: If the parent L2 U2N Relay UE supports the MUSIM feature, it can forward the paging cause to the connected L2 U2N Remote UE or to the child UE.
1> if in RRC_INACTIVE, for each of the PagingRecord, if any, included in the Paging message, or
1> if in RRC_INACTIVE, for the PagingRecord, if any, included in the UuMessageTransferSidelink message received from the connected parent L2 U2N Relay UE:
2> if the ue-Identity included in the PagingRecord matches the UE's stored fullI-RNTI:
3> if the UE is configured by upper layers with Access Identity 1:
4> initiate the RRC connection resumption procedure according to 5.3.13 with resumeCause set to mps-PriorityAccess;
3> else if the UE is configured by upper layers with Access Identity 2:
4> initiate the RRC connection resumption procedure according to 5.3.13 with resumeCause set to mcs-PriorityAccess;
3> else if the UE is configured by upper layers with one or more Access Identities equal to 11-15:
4> initiate the RRC connection resumption procedure according to 5.3.13 with resumeCause set to highPriorityAccess;
3> else if mt-SDT indication was included in the Paging message and if the conditions for initiating SDT for a resume procedure initiated in response to RAN paging according to 5.3.13.1b are fulfilled:
4> if pagingGroupList was not included in the Paging message; or
4> if pagingGroupList was included in the Paging message but the UE has not joined any MBS session(s) indicated by the TMGI(s) included in the pagingGroupList; or
4> if pagingGroupList was included in the Paging message, all the MBS session(s) indicated by the TMGI(s) included in the pagingGroupList that the UE has joined are configured to be received in RRC_INACTIVE, and inactiveReceptionAllowed was included for all these MBS session(s):
5> initiate the RRC connection resumption procedure according to 5.3.13 with resumeCause set to mt-SDT;
NOTE 1a: If a UE receives a Paging message including mt-SDT indication and inactiveReceptionAllowed indications for all the multicast session(s) the UE has joined and the UE initiates RRC connection resume, the UE starts monitoring the corresponding G-RNTI(s), if configured, and if multicast MCCH is present, the UE starts monitoring the Multicast MCCH-RNTI and acquires the MBSMulticastConfiguration message on multicast MCCH.
4> else:
5> initiate the RRC connection resumption procedure according to 5.3.13 with resumeCause set to mt-Access;
3> else:
4> initiate the RRC connection resumption procedure according to 5.3.13 with resumeCause set to mt-Access;
NOTE 2: If both conditions for initiating MT-SDT and MO-SDT according to 5.3.13.1b are fulfilled, UE may initiate RRC connection resumption procedure for MT-SDT or MO-SDT based on implementation.
NOTE 3: A MUSIM UE may not initiate the RRC connection resumption procedure, e.g. when it decides not to respond to the Paging message due to UE implementation constraints as specified in TS 24.501 [23].
2> else if the ue-Identity included in the PagingRecord matches the UE identity allocated by upper layers:
3> if upper layers indicate the support of paging cause:
4> forward the ue-Identity, accessType (if present) and paging cause (if determined) to the upper layers;
3> else:
4> forward the ue-Identity and accessType (if present) to the upper layers;
3> perform the actions upon going to RRC_IDLE as specified in 5.3.11 with release cause 'other';
1> if in RRC_IDLE, for each TMGI included in pagingGroupList, if any, included in the Paging message:
2> if the UE has joined an MBS session indicated by the TMGI included in the pagingGroupList:
3> forward the TMGI to the upper layers;
1> if in RRC_INACTIVE and the UE has joined one or more MBS session(s) indicated by the TMGI(s) included in the pagingGroupList:
2> if PagingRecordList is not included in the Paging message; or
2> if none of the ue-Identity included in any of the PagingRecord matches the UE identity allocated by upper layers or the UE's stored fullI-RNTI:
3> if the UE is not configured to receive multicast in RRC_INACTIVE for at least one of the MBS sessions indicated by the TMGI(s) included in pagingGroupList that the UE has joined:
4> initiate the RRC connection resumption procedure according to 5.3.13 with resumeCause set as below;
5> if the UE is configured by upper layers with Access Identity 1:
6> set resumeCause to mps-PriorityAccess;
5> else if the UE is configured by upper layers with Access Identity 2:
6> set resumeCause to mcs-PriorityAccess;
5> else if the UE is configured by upper layers with one or more Access Identities equal to 11-15:
6> set resumeCause to highPriorityAccess;
5> else:
6> set resumeCause to mt-Access;
3> else if inactiveReceptionAllowed is not included for at least one of the MBS sessions indicated by the TMGI(s) included in pagingGroupList that the UE has joined:
4> initiate the RRC connection resumption procedure according to 5.3.13.1d;
3> else:
4> start monitoring the G-RNTI(s), if configured, corresponding to the TMGI(s);
4> if the UE was notified to stop monitoring the G-RNTI(s) for all the joined multicast sessions that are configured for reception in RRC_INACTIVE:
5> apply the multicast PTM configuration provided in RRCRelease;
5> if multicast MCCH is present:
6> start monitoring the Multicast MCCH-RNTI;
6> acquire the MBSMulticastConfiguration message on multicast MCCH;
4> else if the UE was notified to stop monitoring the G-RNTI for at least one of the multicast sessions indicated by the TMGI(s) included in pagingGroupList for which the PTM configuration was not included in RRCRelease message:
5> apply the multicast PTM configuration provided in RRCRelease;
5> acquire the MBSMulticastConfiguration message on multicast MCCH;
2> else if the ue-Identity included in any of the PagingRecord matches the UE identity allocated by upper layers:
3> forward the TMGI(s) to the upper layers;
1> if the UE is acting as a L2 U2N Relay UE in case of single hop or L2 Last U2N Relay UE, for each of the PagingRecord, if any, included in the Paging message:
2> if the ue-Identity included in the PagingRecord in the Paging message matches the UE identity in sl-PagingIdentityRemoteUE included in sl-PagingInfo-RemoteUE or sl-PagingInfo-RemoteUE-List received in RemoteUEInformationSidelink message from a L2 U2N Remote UE or from a child L2 U2N Relay UE:
3> inititate the Uu Message transfer in sidelink to that UE as specified in 5.8.9.9;

