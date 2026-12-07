# TS 38.331 v19.3.0 — 5.10.2 Multicast MCCH information acquisition

## 5 Procedures



## 5.10 MBS multicast reception in RRC_INACTIVE



## 5.10.2 Multicast MCCH information acquisition



## 5.10.2.1 General

Figure 5.10.2.1-1: Multicast MCCH information acquisition
The UE applies the multicast MCCH information acquisition procedure to acquire the MBSMulticastConfiguration message from the network. The procedure applies to UEs configured to receive MBS multicast services in RRC_INACTIVE.

## 5.10.2.2 Initiation

If configured to receive MBS multicast services in RRC_INACTIVE, a UE applies the multicast MCCH information acquisition procedure for PTM configuration update and upon selection to a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselection to a cell providing SIB24 (except in case the UE is aware that the multicast sessions that the UE has joined are not available for RRC_INACTIVE in the new cell) and may apply the multicast MCCH information acquisition procedure upon receiving GroupPaging in the paging message. A UE that is receiving MBS multicast data in RRC_INACTIVE shall apply the multicast MCCH information acquisition procedure upon receiving a notification that the multicast MCCH information has changed.
NOTE: It is up to UE implementation how to address a possibility of the UE missing a multicast MCCH change notification.
Unless explicitly stated otherwise in the procedural specification, the multicast MCCH information acquisition procedure overwrites any stored multicast MCCH information as specified in 5.10.1.1, i.e. delta configuration is not applicable for multicast MCCH information and the UE discontinues using a field if it is absent in multicast MCCH information.

## 5.10.2.3 Multicast MCCH information acquisition by the UE

A UE configured to receive an MBS multicast service in RRC_INACTIVE shall:
1> if the procedure is triggered by a multicast MCCH information change notification:
2> start acquiring the MBSMulticastConfiguration message on multicast MCCH in the concerned cell from the slot in which the change notification was received;
1> if the UE selects a new cell (i.e., different from the cell where the UE was configured to receive multicast in RRC_CONNECTED) providing SIB24 or reselects a cell providing SIB24; or
1> if the procedure is triggered by the reception of GroupPaging in the paging message in 5.3.2.3; or
1> if the UE receives RRCRelease configuring the UE to receive MBS multicast in RRC_INACTIVE which does not include PTM configuration for at least one multicast session for which the UE is not indicated to stop monitoring the G-RNTI:
2> acquire the MBSMulticastConfiguration message on multicast MCCH in the concerned cell at the next repetition period.

## 5.10.2.4 Actions upon reception of the MBSMulticastConfiguration message

No UE requirements related to the contents of the MBSMulticastConfiguration message apply other than those specified elsewhere, e.g., within the corresponding field descriptions.

