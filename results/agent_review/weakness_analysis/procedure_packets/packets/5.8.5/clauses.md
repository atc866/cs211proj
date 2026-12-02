# TS 38.331 v19.3.0 — 5.8.5 Sidelink synchronisation information transmission for NR sidelink communication/discovery/positioning

## 5 Procedures



## 5.8 Sidelink



## 5.8.5 Sidelink synchronisation information transmission for NR sidelink communication/discovery/positioning



## 5.8.5.1 General

Figure 5.8.5.1-1: Synchronisation information transmission for NR sidelink communication/discovery/positioning, in (partial) coverage
Figure 5.8.5.1-2: Synchronisation information transmission for NR sidelink communication/discovery/positioning, out of coverage
The purpose of this procedure is to provide synchronisation information to a UE. This procedure also applies to NR sidelink discovery.

## 5.8.5.2 Initiation

A UE capable of NR sidelink communication/discovery/positioning and SLSS/PSBCH transmission shall, when transmitting NR sidelink communication/discovery/positioning, and if the conditions for NR sidelink communication/discovery/positioning operation are met and when the following conditions are met:
1> if in coverage on the frequency used for NR sidelink communication/discovery/positioning, as defined in TS 38.304 [20]; and has selected GNSS or the cell as synchronization reference as defined in 5.8.6.3; or
1> if out of coverage on the frequency used for NR sidelink communication/discovery/positioning, and the frequency used to transmit NR sidelink communication/discovery is included in sl-FreqInfoToAddModList/sl-FreqInfoToAddModListExt in sl-ConfigDedicatedNR within RRCReconfiguration message or included in sl-FreqInfoList/sl-FreqInfoListSizeExt within SIB12; and has selected GNSS or the cell as synchronization reference as defined in 5.8.6.3:
2> if sl-SyncFreqList is neither included in RRCReconfiguration nor in SIB12; or
2> if sl-SyncFreqList is included in RRCReconfiguration or in SIB12; and if none of the frequency(ies) selected as specified in TS 38.321 [3] is included in the sl-SyncFreqList or the concerned frequency is selected as the synchronisation carrier frequency in accordance with 5.8.6.2; or
2> if sl-SyncFreqList and sl-SyncTxMultiFreq are included in RRCReconfiguration or in SIB12; and if the concerned frequency has been selected for NR sidelink communication transmission as specified in TS 38.321 [3] and is included in sl-SyncFreqList; and if the UE has selected a frequency other than the concerned frequency as the synchronisation carrier frequency in accordance with 5.8.6.2; and if sl-SyncTxDisabled corresponding to the concerned frequency is not configured in RRCReconfiguration or in SIB12:
3> if in RRC_CONNECTED; and if networkControlledSyncTx is configured and set to on; or
3> if networkControlledSyncTx is not configured; and for the concerned frequency syncTxThreshIC is configured; and the RSRP measurement of the reference cell, selected as defined in 5.8.6.3, for NR sidelink communication/discovery transmission is below the value of syncTxThreshIC:
4> transmit sidelink SSB on the frequency used for NR sidelink communication/discovery in accordance with 5.8.5.3 and TS 38.211 [16], including the transmission of SLSS as specified in 5.8.5.3 and transmission of MasterInformationBlockSidelink as specified in 5.8.9.4.3;
1> else:
2> if sl-SyncFreqList is not included in SL-PreconfigurationNR; or
2> if sl-SyncFreqList is included in SL-PreconfigurationNR, and if none of the frequency(ies) selected as specified in TS 38.321 [3] is included in the sl-SyncFreqList or the concerned frequency is selected as the synchronisation carrier frequency in accordance with 5.8.6.2; or
2> if sl-SyncFreqList and sl-SyncTxMultiFreq are included in SL-PreconfigurationNR, and if the concerned frequency has been selected for NR sidelink communication transmission as specified in TS 38.321 [3] and included in sl-SyncFreqList; and if the UE has selected a frequency other than the concerned frequency as the synchronisation carrier frequency in accordance with 5.8.6.2; and if sl-SyncTxDisabled corresponding to the concerned frequency is not configured in SL-PreconfigurationNR:
3> for the frequency used for NR sidelink communication/discovery, if syncTxThreshOoC is included in SidelinkPreconfigNR; and the UE is not directly synchronized to GNSS, and the UE has no selected SyncRef UE or the PSBCH-RSRP measurement result of the selected SyncRef UE is below the value of syncTxThreshOoC; or
3> for the frequency used for NR sidelink communication/discovery, if the UE selects GNSS as the synchronization reference source:
4> transmit sidelink SSB on the frequency used for NR sidelink communication/discovery in accordance with 5.8.5.3 and TS 38.211 [16], including the transmission of SLSS as specified in 5.8.5.3 and transmission of MasterInformationBlockSidelink as specified in 5.8.9.4.3;

## 5.8.5.3 Transmission of SLSS

The UE shall select the SLSSID and the slot in which to transmit SLSS as follows:
1> if triggered by NR sidelink communication/discovery/positioning and in coverage on the frequency used for NR sidelink communication/discovery/positioning, as defined in TS 38.304 [20]; or
1> if triggered by NR sidelink communication/discovery/positioning, and out of coverage on the frequency used for NR sidelink communication/discovery/positioning, and the concerned frequency is included in sl-FreqInfoToAddModList/sl-FreqInfoToAddModListExt in sl-ConfigDedicatedNR within RRCReconfiguration message or included in sl-FreqInfoList/sl-FreqInfoToAddModListExt within SIB12 or SIB23 for NR sidelink positioning:
2> if the UE has selected GNSS as synchronization reference in accordance with 5.8.6.2:
3> select SLSSID 0;
3> use sl-SSB-TimeAllocation1 included in the entry of configured sl-SyncConfigList corresponding to the concerned frequency, that includes txParameters and gnss-Sync;
3> select the slot(s) indicated by sl-SSB-TimeAllocation1;
2> if the UE has selected a cell as synchronization reference in accordance with 5.8.6.2:
3> select the SLSSID included in the entry of configured sl-SyncConfigList corresponding to the concerned frequency, that includes txParameters and does not include gnss-Sync;
3> select the slot(s) indicated by sl-SSB-TimeAllocation1;
1> else if triggered by NR sidelink communication/discovery and the UE has GNSS as the synchronization reference:
2> select SLSSID 0;
2> if sl-SSB-TimeAllocation3 is configured for the frequency used in SidelinkPreconfigNR:
3> select the slot(s) indicated by sl-SSB-TimeAllocation3;
2> else:
3> select the slot(s) indicated by sl-SSB-TimeAllocation1;
1> else:
2> select the synchronisation reference UE (i.e. SyncRef UE) as defined in 5.8.6;
2> if the UE has a selected SyncRef UE and inCoverage in the MasterInformationBlockSidelink message received from this UE is set to true; or
2> if the UE has a selected SyncRef UE and inCoverage in the MasterInformationBlockSidelink message received from this UE is set to false while the SLSS from this UE is part of the set defined for out of coverage, see TS 38.211 [16]:
3> select the same SLSSID as the SLSSID of the selected SyncRef UE;
3> select the slot in which to transmit the SLSS according to the sl-SSB-TimeAllocation1 or sl-SSB-TimeAllocation2 included in the preconfigured sidelink parameters corresponding to the concerned frequency, such that the timing is different from the SLSS of the selected SyncRef UE;
2> else if the UE has a selected SyncRef UE and the SLSS from this UE was transmitted on the slot(s) indicated sl-SSB-TimeAllocation3, which is configured for the frequency used in SidelinkPreconfigNR:
3> select SLSSID 337;
3> select the slot(s) indicated by sl-SSB-TimeAllocation2;
2> else if the UE has a selected SyncRef UE:
3> select the SLSSID from the set defined for out of coverage having an index that is 336 more than the index of the SLSSID of the selected SyncRef UE, see TS 38.211 [16];
3> select the slot in which to transmit the SLSS according to sl-SSB-TimeAllocation1 or sl-SSB-TimeAllocation2 included in the preconfigured sidelink parameters corresponding to the concerned frequency, such that the timing is different from the SLSS of the selected SyncRef UE;
2> else (i.e. no SyncRef UE selected):
3> if the UE has not randomly selected an SLSSID:
4> randomly select, using a uniform distribution, an SLSSID from the set of sequences defined for out of coverage except SLSSID 336 and 337, see TS 38.211 [16];
4> select the slot in which to transmit the SLSS according to the sl-SSB-TimeAllocation1 or sl-SSB-TimeAllocation2 (arbitrary selection between these) included in the preconfigured sidelink parameters in SidelinkPreconfigNR corresponding to the concerned frequency;

