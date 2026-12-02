# TS 38.331 v19.3.0 — 5.9.2 MCCH information acquisition

## 5 Procedures



## 5.9 MBS Broadcast



## 5.9.2 MCCH information acquisition



## 5.9.2.1 General

Figure 5.9.2.1-1: MCCH information acquisition
The UE applies the MCCH information acquisition procedure to acquire the MBS broadcast configuration information broadcasted by the network. The procedure applies to MBS capable UEs interested to receive or that are receiving MBS broadcast services that are in RRC_IDLE, RRC_INACTIVE or RRC_CONNECTED with an active BWP with common search space configured by searchSpaceMCCH.

## 5.9.2.2 Initiation

A UE shall apply the MCCH information acquisition procedure upon becoming interested to receive MBS broadcast services. A UE interested to receive MBS broadcast services shall apply the MCCH information acquisition procedure upon entering the cell providing SIB20 (e.g. upon power on, following UE mobility), upon receiving SIB20 of an SCell via dedicated signalling and upon receiving a notification that the MCCH information has changed due to the start of new MBS service(s). A UE that is receiving data via broadcast MRB shall apply the MCCH information acquisition procedure upon receiving a notification that the MCCH information has changed due to MCCH information modification other than the change caused by the start of new MBS service(s).
NOTE 1: It is up to UE implementation how to address a possibility of the UE missing an MCCH change notification.
NOTE 2: It is up to UE implementation to use the Target Service Area in the USD or the ISA(s) in SIB27 to avoid acquiring the MCCH when the UE is outside the MBS service area of the MBS broadcast service.
Unless explicitly stated otherwise in the procedural specification, the MCCH information acquisition procedure overwrites any stored MCCH information, i.e. delta configuration is not applicable for MCCH information and the UE discontinues using a field if it is absent in MCCH information.

## 5.9.2.3 MCCH information acquisition by the UE

An MBS capable UE interested to receive or receiving an MBS broadcast service shall:
1> if the procedure is triggered by an MCCH information change notification:
2> start acquiring the MBSBroadcastConfiguration message on MCCH in the concerned cell from the slot in which the change notification was received;
1> if the UE enters a cell providing SIB20; or
1> if the UE receives sCellSIB20:
2> acquire the MBSBroadcastConfiguration message on MCCH in the concerned cell at the next repetition period.

## 5.9.2.4 Actions upon reception of the MBSBroadcastConfiguration message

No UE requirements related to the contents of the MBSBroadcastConfiguration message apply other than those specified elsewhere e.g. within the corresponding field descriptions.

