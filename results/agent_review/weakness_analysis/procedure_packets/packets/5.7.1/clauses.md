# TS 38.331 v19.3.0 — 5.7.1 DL information transfer

## 5 Procedures



## 5.7 Other



## 5.7.1 DL information transfer



## 5.7.1.1 General

Figure 5.7.1.1-1: DL information transfer
The purpose of this procedure is to transfer NAS dedicated information from NG-RAN to a UE in RRC_CONNECTED or to a UE in RRC_INACTIVE during SDT, or to transfer F1-C related information from IAB Donor-CU to IAB-DU via the collocated IAB-MT in RRC_CONNECTED.

## 5.7.1.2 Initiation

The network initiates the DL information transfer procedure whenever there is a need to transfer NAS dedicated information, or F1-C related information to an IAB-node. The network initiates the DL information transfer procedure by sending the DLInformationTransfer message.

## 5.7.1.3 Reception of the DLInformationTransfer by the UE

Upon receiving DLInformationTransfer message, the UE shall:
1> if dedicatedNAS-Message is included:
2> forward dedicatedNAS-Message to upper layers.
1> if referenceTimeInfo is included:
2> calculate the reference time based on the time, referenceSFN and timeInfoType if it is included;
2> calculate the uncertainty of the reference time based on the uncertainty, if uncertainty is included;
2> inform upper layers of the reference time and, if uncertainty is included, of the uncertainty;
2> ignore all further referenceTimeInfo received in SIB9, if any.
1> if sib9Fallback is included:
2> apply referenceTimeInfo in SIB9.
1> if rxTxTimeDiff-gNB is included:
2> calculate the propagation delay based on the UE Rx-Tx time difference measurement and the received Rx-Tx time difference measurement at the gNB;
2> inform upper layers of the propagation delay.
1> if ta-PDC is set to activate:
2> inform upper layers of the propagation delay determined by the accumulated Timing Advance commands.
1> if clockQualityDetailsLevel is included:
2> store the eventID-TSS as the storedEventID within VarTSS-Info;
2> if the UE is NPN capable and the cell is an NPN-only cell:
3> derive a gNB identity from gNB-ID-Length and cellIdentity of the first NPN-IdentityInfo list entry of NPN-IdentityInfoList in SIB1, and derive the plmn-Identity of the first NPN-Identity list entry of NPN-IdentityList in SIB1 included in the first NPN-IdentityInfo list entry of NPN-IdentityInfoList in SIB1, as defined in TS 38.413 [42];
2> else:
3> derive a gNB identity from gNB-ID-Length and cellIdentity of the first PLMN-IdentityInfo list entry of PLMN-IdentityInfoList in SIB1, and derive the plmn-Identity of the first PLMN-IdentityInfo list entry of PLMN-IdentityInfoList in SIB1, as defined in TS 38.413 [42];
2> store the global gNB identity derived from SIB1 as the storedGlobalGnbID within VarTSS-Info;
2> forward clockQualityDetailsLevel to upper layers.
Upon receiving DLInformationTransfer message, the IAB-MT shall:
1> if dedicatedInfoF1c is included:
2> forward dedicatedInfoF1c to the collocated IAB-DU.

