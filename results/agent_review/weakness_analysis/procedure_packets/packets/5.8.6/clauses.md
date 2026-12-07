# TS 38.331 v19.3.0 — 5.8.6 Sidelink synchronisation reference

## 5 Procedures



## 5.8 Sidelink



## 5.8.6 Sidelink synchronisation reference



## 5.8.6.1 General

The purpose of this procedure is to select a synchronisation reference and used when transmitting NR sidelink communication/discovery. This procedure also applies to NR sidelink discovery.

## 5.8.6.2 Selection and reselection of synchronisation reference

The UE shall for frequency(ies) which have been selected for NR sidelink communication/discovery as specified in TS 38.321 [3]:
1> if sl-SyncFreqList is not included in RRCReconfiguration nor in SIB12; or
1> if sl-SyncFreqList is included in RRCReconfiguration or in SIB12, and none of the frequency(ies) selected as specified in TS 38.321 [3] is included in the syncFreqList:
2> if the frequency used for NR sidelink communication/discovery is included in sl-FreqInfoToAddModList in sl-ConfigDedicatedNR within RRCReconfiguration message or included in sl-ConfigCommonNR within SIB12, and sl-SyncPriority is configured for the concerned frequency and set to gnbEnb:
3> select a cell as the synchronization reference source as defined in 5.8.6.3:
NOTE 1: When an out of coverage L2 U2N Remote UE receives SIB12 with sl-SyncPriority set to gnbEnb, the L2 U2N Remote UE continues using the current synchronization source until higher priority synchronization source is found or the current synchronization source becomes unreliable.
2> else if the frequency used for NR sidelink communication/discovery is included in sl-FreqInfoToAddModList in sl-ConfigDedicatedNR within RRCReconfiguration message or included in sl-ConfigCommonNR within SIB12, and sl-SyncPriority for the concerned frequency is not configured or is set to gnss, and GNSS is reliable in accordance with TS 38.101-1 [15] and TS 38.133 [14]:
3> select GNSS as the synchronization reference source;
2> else if the frequency used for NR sidelink communication/discovery is included in SL-PreconfigurationNR, and sl-SyncPriority in SidelinkPreconfigNR is set to gnss and GNSS is reliable in accordance with TS 38.101-1 [15] and TS 38.133 [14]:
3> select GNSS as the synchronization reference source;
2> else:
3> perform synchronization reference search procedure as defined in 5.8.6.2b on each frequency which is used for NR sidelink communication/discovery;
3> if the UE has not selected any synchronization reference:
4> for each frequency which is used for NR sidelink communication/discovery:
5> if the UE detects one or more SLSSIDs for which the PSBCH-RSRP exceeds the minimum requirement defined in TS 38.133 [14] by sl-SyncRefMinHyst and for which the UE received the corresponding MasterInformationBlockSidelink message (candidate SyncRef UEs), or if the UE detects GNSS that is reliable in accordance with TS 38.101-1 [15] and TS 38.133 [14], or if the UE detects a cell, select a synchronization reference according to the priority group order as defined in 5.8.6.2a:
1> if sl-SyncFreqList is included in RRCReconfiguration or in SIB12, and includes at least one of the concerned frequency(ies)
2> if the concerned frequency(ies) are included in sl-FreqInfoToAddModList/sl-FreqInfoToAddModListExt in sl-ConfigDedicatedNR within RRCReconfiguration message or included in sl-ConfigCommonNR within SIB12, and sl-SyncPriority is configured for the concerned frequency(ies) and set to gnbEnb:
3> select one frequency from the concerned frequency(ies) which are included in sl-SyncFreqList as the synchronisation carrier frequency;
3> select a cell in accordance with the synchronisation carrier frequency as the synchronization reference source as defined in 5.8.6.3:
2> else if the concerned frequency(ies) are included in sl-FreqInfoToAddModList/sl-FreqInfoToAddModListExt in sl-ConfigDedicatedNR within RRCReconfiguration message or included in sl-ConfigCommonNR within SIB12, and sl-SyncPriority for concerned frequency(ies) are not configured or are set to gnss, and GNSS is reliable in accordance with TS 38.101-1 [15] and TS 38.133 [14]; or if the concerned frequency(ies) are included in SL-PreconfigurationNR, and sl-SyncPriority in SidelinkPreconfigNR is set to gnss and GNSS is reliable in accordance with TS 38.101-1 [15] and TS 38.133 [14]:
3> select one frequency from the concerned frequency(ies) which are included in sl-SyncFreqList as the synchronisation carrier frequency;
3> select GNSS in accordance with the synchronisation carrier frequency as the synchronization reference source;
2> else:
3> perform a synchronization reference search procedure as defined in 5.8.6.2b on each concerned frequency which is included in sl-SyncFreqList;
3> if the UE has not selected any synchronization reference:
4> for each concerned frequency which is included in sl-SyncFreqList:
5> if the UE detects one or more SLSSIDs for which the PSBCH-RSRP exceeds the minimum requirement defined in TS 38.133 [14] by sl-SyncRefMinHyst and for which the UE received the corresponding MasterInformationBlockSidelink message (candidate SyncRef UEs), or if the UE detects GNSS that is reliable in accordance with TS 38.101-1 [15] and TS 38.133 [14], or if the UE detects a cell,
6> select the synchronisation reference source(s) according to the following priority group order as defined in 5.8.6.2a;
6> select the frequency with the highest synchronisation reference source priority as the synchronisation carrier frequency, according to the following priority group order as defined in 5.8.6.2a, and consider the synchornization reference source (i.e. eNB/gNB, GNSS or SyncRef UE) that selected on the synchronisation carrier frequency as the synchronization reference:
NOTE 2: How the UE achieves subframe boundary alignment between V2X sidelink communication and NR sidelink communication/discovery (if both are performed by the UE) is as specified in TS 38.213, clause 16.7.

## 5.8.6.2a Sidelink synchronization reference priority group order

1> if sl-SyncPriority corresponding to the concerned frequency is set to gnbEnb:
2> UEs of which SLSSID is part of the set defined for in coverage, and inCoverage, included in the MasterInformationBlockSidelink message received from this UE, is set to true, starting with the UE with the highest PSBCH-RSRP result (priority group 1);
2> UE of which SLSSID is part of the set defined for in coverage, and inCoverage, included in the MasterInformationBlockSidelink message received from this UE, is set to false, starting with the UE with the highest PSBCH-RSRP result (priority group 2);
2> GNSS that is reliable in accordance with TS 38.101-1 [15] and TS 38.133 [14] (priority group 3);
2> UEs of which SLSSID is 0, and inCoverage, included in the MasterInformationBlockSidelink message received from this UE, is set to true, or of which SLSSID is 0 and SLSS is transmitted on slot(s) indicated by sl-SSB-TimeAllocation3, starting with the UE with the highest PSBCH-RSRP result (priority group 4);
2> UEs of which SLSSID is 0 and SLSS is not transmitted on slot(s) indicated by sl-SSB-TimeAllocation3, and inCoverage, included in the MasterInformationBlockSidelink message received from this UE, is set to false, starting with the UE with the highest PSBCH-RSRP result (priority group 5);
2> UEs of which SLSSID is 337 and inCoverage, included in the MasterInformationBlockSidelink message received from this UE, is set to false, starting with the UE with the highest PSBCH-RSRP result (priority group 5);
2> Other UEs, starting with the UE with the highest PSBCH-RSRP result (priority group 6);
1> if sl-SyncPriority corresponding to the concerned frequency is set to gnss, and sl-NbAsSync is set to true:
2> UEs of which SLSSID is 0, and inCoverage, included in the MasterInformationBlockSidelink message received from this UE, is set to true, or of which SLSSID is 0 and SLSS is transmitted on slot(s) indicated by sl-SSB-TimeAllocation3, starting with the UE with the highest PSBCH-RSRP result (priority group 1);
2> UEs of which SLSSID is 0 and SLSS is not transmitted on slot(s) indicated by sl-SSB-TimeAllocation3, and inCoverage, included in the MasterInformationBlockSidelink message received from this UE, is set to false, starting with the UE with the highest PSBCHS-RSRP result (priority group 2);
2> UEs of which SLSSID is 337 and inCoverage, included in the MasterInformationBlockSidelink message received from this UE, is set to false, starting with the UE with the highest PSBCH-RSRP result (priority group 2);
2> the cell detected by the UE as defined in 5.8.6.3 (priority group 3);
2> UEs of which SLSSID is part of the set defined for in coverage, and inCoverage, included in the MasterInformationBlockSidelink message received from this UE, is set to true, starting with the UE with the highest PSBCH-RSRP result (priority group 4);
2> UE of which SLSSID is part of the set defined for in coverage, and inCoverage, included in the MasterInformationBlockSidelink message received from this UE, is set to false, starting with the UE with the highest PSBCH-RSRP result (priority group 5);
2> Other UEs, starting with the UE with the highest S-RSRP result (priority group 6);
1> if sl-SyncPriority corresponding to the concerned frequency is set to gnss, and sl-NbAsSync is set to false:
2> UEs of which SLSSID is 0, and inCoverage, included in the MasterInformationBlockSidelink message received from this UE, is set to true, or of which SLSSID is 0 and SLSS is transmitted on slot(s) indicated by sl-SSB-TimeAllocation3, starting with the UE with the highest PSBCH-RSRP result (priority group 1);
2> UEs of which SLSSID is 0 and SLSS is not transmitted on slot(s) indicated by sl-SSB-TimeAllocation3, and inCoverage, included in the MasterInformationBlockSidelink message received from this UE, is set to false, starting with the UE with the highest PSBCHS-RSRP result (priority group 2);
2> UEs of which SLSSID is 337 and inCoverage, included in the MasterInformationBlockSidelink message received from this UE, is set to false, starting with the UE with the highest PSBCH-RSRP result (priority group 2);
2> Other UEs, starting with the UE with the highest PSBCH-RSRP result (priority group 3);

## 5.8.6.2b Sidelink synchronization reference search

The UE shall for the indicated frequency(ies)
1> perform a full search (i.e. covering all subframes and all possible SLSSIDs) on each indicated frequency to detect candidate SLSS, in accordance with TS 38.133 [14];
1> when evaluating the one or more detected SLSSIDs, apply layer 3 filtering as specified in 5.5.3.2 using the preconfigured sl-filterCoefficient, before using the PSBCH-RSRP measurement results;
1> if the UE has selected a SyncRef UE:
2> if the PSBCH-RSRP of the strongest candidate SyncRef UE exceeds the minimum requirement TS 38.133 [14] by sl-SyncRefMinHyst and the strongest candidate SyncRef UE belongs to the same priority group as the current SyncRef UE and the PSBCH-RSRP of the strongest candidate SyncRef UE exceeds the PSBCH-RSRP of the current SyncRef UE by syncRefDiffHyst; or
2> if the PSBCH-RSRP of the candidate SyncRef UE exceeds the minimum requirement TS 38.133 [14] by sl-SyncRefMinHyst and the candidate SyncRef UE belongs to a higher priority group than the current SyncRef UE; or
2> if GNSS becomes reliable in accordance with TS 38.101-1 [15] and TS 38.133 [14], and GNSS belongs to a higher priority group than the current SyncRef UE; or
2> if a cell is detected and gNB/eNB (if sl-NbAsSync is set to true) belongs to a higher priority group than the current SyncRef UE; or
2> if the PSBCH-RSRP of the current SyncRef UE is less than the minimum requirement defined in TS 38.133 [14]:
3> consider no SyncRef UE to be selected;
1> if the UE has selected GNSS as the synchronization reference for NR sidelink communication/discovery:
2> if the PSBCH-RSRP of the candidate SyncRef UE exceeds the minimum requirement defined in TS 38.133 [14] by sl-SyncRefMinHyst and the candidate SyncRef UE belongs to a higher priority group than GNSS; or
2> if GNSS becomes not reliable in accordance with TS 38.101-1 [15] and TS 38.133 [14]:
3> consider GNSS not to be selected;
1> if the UE has selected cell as the synchronization reference for NR sidelink communication/discovery:
2> if the PSBCH-RSRP of the candidate SyncRef UE exceeds the minimum requirement defined in TS 38.133 [14] by sl-SyncRefMinHyst and the candidate SyncRef UE belongs to a higher priority group than gNB/eNB; or
2> if the selected cell is not detected:
3> consider the cell not to be selected;

## 5.8.6.3 Sidelink communication transmission reference cell selection

A UE capable of NR sidelink communication/discovery that is configured by upper layers to transmit NR sidelink communication/discovery shall:
1> for the frequency used to transmit NR sidelink communication/discovery, select a cell to be used as reference for synchronization in accordance with the following:
2> if the frequency concerns the primary frequency:
3> use the PCell or the serving cell as reference;
2> else if the frequency concerns a secondary frequency:
3> use the concerned SCell as reference;
2> else if the UE is in coverage of the concerned frequency:
3> use the DL frequency paired with the one used to transmit NR sidelink communication/discovery as reference;
2> else (i.e., out of coverage on the concerned frequency):
3> use the PCell or the serving cell as reference, if needed;

