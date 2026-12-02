# TS 38.331 v19.3.0 — 5.9.3 Broadcast MRB configuration

## 5 Procedures



## 5.9 MBS Broadcast



## 5.9.3 Broadcast MRB configuration



## 5.9.3.1 General

The broadcast MRB configuration procedure is used by the UE to configure PDCP, RLC, MAC and the physical layer upon starting and/or stopping to receive a broadcast MRB transmitted on MTCH, or upon modification of a configuration of a broadcast MRB received by the UE. The procedure applies to MBS capable UEs that are interested to receive or that are receiving an MBS broadcast service that are in RRC_IDLE, RRC_INACTIVE or RRC_CONNECTED with an active BWP with common search space configured by searchSpaceMTCH or searchSpaceMCCH and, for a MBS ISA capable UEs, are located within the ISA associated with the MBS service, if any.
NOTE 1: How to perform a modification of a broadcast MRB which is already configured in the UE is left to UE implementation.
NOTE 2: It is up to UE implementation to use either the Target Service Area in the USD or the ISA(s) in SIB27, if provided, for broadcast MRB configuration in NTN.

## 5.9.3.2 Initiation

The UE applies the broadcast MRB establishment procedure to start receiving an MBS session of an MBS broadcast service it is interested in. The procedure may be initiated e.g. upon start of the MBS session, upon entering a cell providing an MBS broadcast service which is not associated with any ISA and the UE is interested in, upon becoming interested in the ongoing MBS broadcast service, upon removal of the UE capability limitations inhibiting reception of the ongoing MBS broadcast service UE is interested in, upon entering the ISA(s) associated with an MBS broadcast service the UE is interested in.
The UE applies the broadcast MRB release procedure to stop receiving a session of an MBS broadcast service. The procedure may be initiated e.g. upon stop of the MBS session, upon leaving the cell broadcasting the MBS service the UE is interested in, upon losing interest in the MBS service, when capability limitations start inhibiting reception of the concerned service, upon leaving the ISA(s) associated with an MBS broadcast service the UE is interested in.

## 5.9.3.3 Broadcast MRB establishment

Upon a broadcast MRB establishment, the UE shall:
1> establish a PDCP entity and an RLC entity in accordance with MRB-InfoBroadcast for this broadcast MRB included in the MBSBroadcastConfiguration message and the configuration specified in 9.1.1.7;
1> configure the MAC layer in accordance with the mtch-SchedulingInfo (if included);
1> configure the physical layer in accordance with the mbs-SessionInfoList, searchSpaceMTCH, and pdsch-ConfigMTCH, applicable for the broadcast MRB;
1> if an SDAP entity with the received mbs-SessionId does not exist:
2> establish an SDAP entity as specified in TS 37.324 [24] clause 5.1.1;
2> indicate the establishment of the user plane resources for the mbs-SessionId to upper layers;
1> receive DL-SCH on the cell where the MBSBroadcastConfiguration message was received for the established broadcast MRB using g-RNTI and mtch-SchedulingInfo (if included) in this message for this MBS broadcast service.

## 5.9.3.4 Broadcast MRB release

Upon broadcast MRB release for MBS broadcast service, the UE shall:
1> release the PDCP entity, RLC entity as well as the related MAC and physical layer configuration;
1> if the SDAP entity associated with the corresponding mbs-SessionId has no associated MRB:
2> release the SDAP entity, as specified in TS 37.324 [24] clause 5.1.2;
2> indicate the release of the user plane resources for the mbs-SessionId to upper layers.

