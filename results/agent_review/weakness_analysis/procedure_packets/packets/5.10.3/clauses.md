# TS 38.331 v19.3.0 — 5.10.3 MRB configuration

## 5 Procedures



## 5.10 MBS multicast reception in RRC_INACTIVE



## 5.10.3 MRB configuration



## 5.10.3.1 General

The multicast MRB configuration procedure is used by the UE in RRC_INACTIVE state to configure PDCP, RLC, MAC entities and the physical layer upon PTM configuration update and moving to a cell providing SIB24. The UE may perform multicast MRB modification or release/establishment when PTM configuration is updated via multicast MCCH or when it moves to a cell where the PDCP COUNT of the corresponding multicast MRB is not synchronized within the RNA. The UE may perform multicast MRB modification when it moves to a cell where the PDCP COUNT of the corresponding multicast MRB is synchronized within the RNA. The UE resets MAC upon cell selection or reselection.
NOTE: How to perform modification of a multicast MRB which is already configured in the UE is left to UE implementation.
Upon moving to a cell where the PDCP COUNT of a multicast MRB is not synchronized, an indication is sent to the lower layer to inform the PDCP COUNT non-synchronization of the corresponding multicast MRB. Upon transition from RRC_CONNECTED to RRC_INACTIVE in the same cell, the UE can continue using the multicast MRBs used in RRC_CONNECTED and in this case, the same LCIDs are used for the same multicast MRBs. Upon transition from RRC_INACTIVE to RRC_CONNECTED, the UE releases the MRBs configured in RRCRelease or multicast MCCH and performs delta configuration based on the stored MRB configuration from RRC_CONNECTED, if not indicated to perform full configuration.

## 5.10.3.2 Multicast MRB establishment

Upon establishment of a multicast MRB, the UE shall:
1> establish a PDCP entity and an RLC entity in accordance with mrb-ListMulticast for this multicast MRB included in the MBSMulticastConfiguration message;
1> configure the MAC layer in accordance with the mtch-SchedulingInfo (if included);
1> configure the physical layer in accordance with the mbs-SessionInfoListMulticast, searchSpaceMulticastMTCH, and pdsch-ConfigMTCH, applicable for the multicast MRB;
1> if an SDAP entity with the received mbs-SessionId does not exist:
2> establish an SDAP entity as specified in TS 37.324 [24] clause 5.1.1;
2> indicate the establishment of the user plane resources for the mbs-SessionId to upper layers;
1> receive DL-SCH for the established multicast MRB using g-RNTI (if not indicated to stop monitoring this G-RNTI) and mtch-SchedulingInfo (if included) in this message for this MBS multicast service.

## 5.10.3.3 Multicast MRB release

Upon release of a multicast MRB, the UE shall:
1> release the PDCP entity, RLC entity as well as the related MAC and physical layer configuration;
1> if the SDAP entity associated with the corresponding mbs-SessionId has no associated MRB:
2> release the SDAP entity, as specified in TS 37.324 [24] clause 5.1.2;
2> indicate the release of the user plane resources for the mbs-SessionId to upper layers.

