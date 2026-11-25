# TS 38.331 v19.3.0 — 5.5.2 Measurement configuration

## 5 Procedures



## 5.5 Measurements



## 5.5.2 Measurement configuration



## 5.5.2.1 General

The network applies the procedure as follows:
- to ensure that, whenever the UE has a measConfig associated with a CG, it includes a measObject for the SpCell and for each NR SCell of the CG to be measured;
- to configure at most one measurement identity across all CGs using a reporting configuration with the reportType set to reportCGI;
- to configure at most one measurement identity per the node hosting PDCP entity using a reporting configuration with the ul-DelayValueConfig;
- to configure at most one measurement identity per the node hosting PDCP entity using a reporting configuration with the ul-ExcessDelayConfig;
- to ensure that, in the measConfig associated with a CG:
- for all SSB based measurements there is at most one measurement object with the same ssbFrequency;
- an smtc1 included in any measurement object with the same ssbFrequency has the same value and that an smtc2 included in any measurement object with the same ssbFrequency has the same value and that an smtc3list included in any measurement object with the same ssbFrequency has the same value and that an smtc4list included in any measurement object with the same ssbFrequency has the same value and that an smtc5list included in any measurement object with the same ssbFrequency has the same value;
- to ensure that all measurement objects configured in this specification and in TS 36.331 [10] with the same ssbFrequency have the same ssbSubcarrierSpacing;
- to ensure that, if a measurement object associated with the MCG has the same ssbFrequency as a measurement object associated with the SCG:
- for that ssbFrequency, the measurement window according to the smtc1 configured by the MCG includes the measurement window according to the smtc1 configured by the SCG, or vice-versa, with an accuracy of the maximum receive timing difference specified in TS 38.133 [14].
- if both measurement objects are used for RSSI measurements, bits in measurementSlots in both objects corresponding to the same slot are set to the same value. Also, the endSymbol is the same in both objects.
- to ensure that, if a measurement object has the same ssbFrequency as a measurement object configured in TS 36.331 [10]:
- for that ssbFrequency, the measurement window according to the smtc configured in TS 36.331 [10] includes the measurement window according to the smtc1 configured in TS 38.331, or vice-versa, with an accuracy of the maximum receive timing difference specified in TS 38.133 [14].
- if both measurement objects are used for RSSI measurements, bits in measurementSlots in both objects corresponding to the same slot are set to the same value. Also, the endSymbol is the same in both objects.
- when the UE is in NE-DC, NR-DC, or NR standalone, to configure at most one measurement identity across all CGs using a reporting configuration with the reportType set to reportSFTD;
For CSI-RS resources, the network applies the procedure as follows:
- to ensure that all CSI-RS resources configured in each measurement object have the same center frequency, (startPRB+floor(nrofPRBs/2))
- to ensure that the total number of CSI-RS resources configured in each measurement object does not exceed the maximum number specified in TS 38.214 [19].
The UE shall:
1> if the received measConfig includes the measObjectToRemoveList:
2> perform the measurement object removal procedure as specified in 5.5.2.4;
1> if the received measConfig includes the measObjectToAddModList:
2> perform the measurement object addition/modification procedure as specified in 5.5.2.5;
1> if the received measConfig includes the reportConfigToRemoveList:
2> perform the reporting configuration removal procedure as specified in 5.5.2.6;
1> if the received measConfig includes the reportConfigToAddModList:
2> perform the reporting configuration addition/modification procedure as specified in 5.5.2.7;
1> if the received measConfig includes the quantityConfig:
2> perform the quantity configuration procedure as specified in 5.5.2.8;
1> if the received measConfig includes the measIdToRemoveList:
2> perform the measurement identity removal procedure as specified in 5.5.2.2;
1> if the received measConfig includes the measIdToAddModList:
2> perform the measurement identity addition/modification procedure as specified in 5.5.2.3;
1> if the received measConfig includes the measGapConfig:
2> perform the measurement gap configuration procedure as specified in 5.5.2.9;
1> if the received measConfig includes the measGapSharingConfig:
2> perform the measurement gap sharing configuration procedure as specified in 5.5.2.11;
1> if the received measConfig includes the s-MeasureConfig:
2> if s-MeasureConfig is set to ssb-RSRP, set parameter ssb-RSRP of s-MeasureConfig within VarMeasConfig to the threshold value of the RSRP indicated by the received value of s-MeasureConfig which is derived as specified in 6.3.2;
2> else, set parameter csi-RSRP of s-MeasureConfig within VarMeasConfig to the threshold value of the RSRP indicated by the received value of s-MeasureConfig which is derived as specified in 6.3.2.
1> if the received measConfig includes the effectiveMeasWindowConfig:
2> perform the effective measurement window configuration as specified in 5.5.2.12;
1> if the received measConfig includes the speedStatePars:
2> set the parameter speedStatePars within VarMeasConfig to the received value of speedStatePars;

## 5.5.2.2 Measurement identity removal

The UE shall:
1> for each measId included in the received measIdToRemoveList that is part of the current UE configuration in VarMeasConfig:
2> remove the entry with the matching measId from the measIdList within the VarMeasConfig;
2> remove the measurement reporting entry for this measId from the VarMeasReportList, if included;
2> stop the periodical reporting timer or timer T321 or timer T322, whichever one is running, and reset the associated information (e.g. timeToTrigger) for this measId.
2> if the reportType is set to reportOnScellActivation in the reportConfig associated with this measId:
3> indicate to lower layer to disable the measurement reporting for fast unknown SCell activation.
NOTE: The UE does not consider the message as erroneous if the measIdToRemoveList includes any measId value that is not part of the current UE configuration.

## 5.5.2.3 Measurement identity addition/modification

The network applies the procedure as follows:
- configure a measId only if the corresponding measurement object, the corresponding reporting configuration and the corresponding quantity configuration, are configured.
The UE shall:
1> for each measId included in the received measIdToAddModList:
2> if an entry with the matching measId exists in the measIdList within the VarMeasConfig:
3> replace the entry with the value received for this measId;
2> else:
3> add a new entry for this measId to the measIdList within the VarMeasConfig;
2> remove the measurement reporting entry for this measId from the VarMeasReportList, if included;
2> stop the periodical reporting timer or timer T321 or timer T322, whichever one is running, and reset the associated information (e.g. timeToTrigger) for this measId;
NOTE 1: If the measId associated with reportConfig for conditional reconfiguration is modified, the conditions are considered to be not fulfilled as specified in 5.3.5.13.4.
2> if the reportType is set to reportCGI in the reportConfig associated with this measId:
3> if the measObject associated with this measId concerns E-UTRA:
4> if the useAutonomousGaps is included in the reportConfig associated with this measId:
5> start timer T321 with the timer value set to 200 ms for this measId;
4> else:
5> start timer T321 with the timer value set to 1 second for this measId;
3> if the measObject associated with this measId concerns NR:
4> if the measObject associated with this measId concerns FR1:
5> if the useAutonomousGaps is included in the reportConfig associated with this measId:
6> if the UE is an (e)RedCap UE with 1 Rx branch
7> start timer T321 with the timer value set to 3 seconds for this measId;
6> else
7> start timer T321 with the timer value set to 2 seconds for this measId;
5> else:
6> start timer T321 with the timer value set to 2 seconds for this measId;
4> if the measObject associated with this measId concerns FR2:
5> if the useAutonomousGaps is included in the reportConfig associated with this measId:
6> if the UE is a RedCap UE with 1 Rx branch
7> start timer T321 with the timer value set to 6 seconds for this measId;
6> else
7> start timer T321 with the timer value set to 5 seconds for this measId;
5> else:
6> start timer T321 with the timer value set to 16 seconds for this measId.
2> if the reportType is set to reportSFTD in the reportConfigNR associated with this measId and the drx-SFTD-NeighMeas is included:
3> if the measObject associated with this measId concerns FR1:
4> start timer T322 with the timer value set to 3 seconds for this measId;
3> if the measObject associated with this measId concerns FR2:
4> start timer T322 with the timer value set to 24 seconds for this measId.
2> if the reportType is set to reportOnScellActivation in the reportConfig associated with this measId:
3> indicate to lower layer to enable the measurement reporting for fast unknown SCell activation.

## 5.5.2.4 Measurement object removal

The UE shall:
1> for each measObjectId included in the received measObjectToRemoveList that is part of measObjectList in VarMeasConfig:
2> remove the entry with the matching measObjectId from the measObjectList within the VarMeasConfig;
2> remove all measId associated with this measObjectId from the measIdList within the VarMeasConfig, if any;
2> if a measId is removed from the measIdList:
3> remove the measurement reporting entry for this measId from the VarMeasReportList, if included;
3> stop the periodical reporting timer or timer T321 or timer T322, whichever is running, and reset the associated information (e.g. timeToTrigger) for this measId.
NOTE: The UE does not consider the message as erroneous if the measObjectToRemoveList includes any measObjectId value that is not part of the current UE configuration.

## 5.5.2.5 Measurement object addition/modification

The UE shall:
1> for each measObjectId included in the received measObjectToAddModList:
2> if an entry with the matching measObjectId exists in the measObjectList within the VarMeasConfig, for this entry:
3> reconfigure the entry with the value received for this measObject, except for the fields cellsToAddModList, excludedCellsToAddModList, allowedCellsToAddModList, cellsToRemoveList, excludedCellsToRemoveList, allowedCellsToRemoveList, tx-PoolMeasToRemoveList, tx-PoolMeasToAddModList, ssb-PositionQCL-CellsToRemoveList, ssb-PositionQCL-CellsToAddModList, cca-CellsToRemoveList, and cca-CellsToAddModList;
3> if the received measObject includes the cellsToRemoveList:
4> for each physCellId included in the cellsToRemoveList:
5> remove the entry with the matching physCellId from the cellsToAddModList;
3> if the received measObject includes the cellsToAddModList:
4> for each physCellId value included in the cellsToAddModList:
5> if an entry with the matching physCellId exists in the cellsToAddModList:
6> replace the entry with the value received for this physCellId;
5> else:
6> add a new entry for the received physCellId to the cellsToAddModList;
3> if the received measObject includes the excludedCellsToRemoveList:
4> for each pci-RangeIndex included in the excludedCellsToRemoveList:
5> remove the entry with the matching pci-RangeIndex from the excludedCellsToAddModList;
NOTE 1: For each pci-RangeIndex included in the excludedCellsToRemoveList that concerns overlapping ranges of cells, a cell is removed from the exclude-list of cells only if all PCI ranges containing it are removed.
3> if the received measObject includes the excludedCellsToAddModList:
4> for each pci-RangeIndex included in the excludedCellsToAddModList:
5> if an entry with the matching pci-RangeIndex is included in the excludedCellsToAddModList:
6> replace the entry with the value received for this pci-RangeIndex;
5> else:
6> add a new entry for the received pci-RangeIndex to the excludedCellsToAddModList;
3> if the received measObject includes the allowedCellsToRemoveList:
4> for each pci-RangeIndex included in the allowedCellsToRemoveList:
5> remove the entry with the matching pci-RangeIndex from the allowedCellsToAddModList;
NOTE2: For each pci-RangeIndex included in the allowedCellsToRemoveList that concerns overlapping ranges of cells, a cell is removed from the allow-list of cells only if all PCI ranges containing it are removed.
3> if the received measObject includes the allowedCellsToAddModList:
4> for each pci-RangeIndex included in the allowedCellsToAddModList:
5> if an entry with the matching pci-RangeIndex is included in the allowedCellsToAddModList:
6> replace the entry with the value received for this pci-RangeIndex;
5> else:
6> add a new entry for the received pci-RangeIndex to the allowedCellsToAddModList
3> for each measId associated with this measObjectId in the measIdList within the VarMeasConfig, if any:
4> if the UE does not support Uplink PDCP delay measurements upon MO update; or
4> if the UE supports Uplink PDCP delay measurements upon MO update and if ul-DelayValueConfig or ul-ExcessDelayConfig is not configured for the associated reportConfig:
5> remove the measurement reporting entry for this measId from the VarMeasReportList, if included;
5> stop the periodical reporting timer or timer T321 or timer T322, whichever one is running, and reset the associated information (e.g. timeToTrigger) for this measId;
3> if the received measObject includes the tx-PoolMeasToRemoveList:
4> for each transmission resource pool indicated in tx-PoolMeasToRemoveList:
5> remove the entry with the matching identity of the transmission resource pool from the tx-PoolMeasToAddModList;
3> if the received measObject includes the tx-PoolMeasToAddModList:
4> for each transmission resource pool indicated in tx-PoolMeasToAddModList:
5> if an entry with the matching identity of the transmission resource pool exists in the tx-PoolMeasToAddModList:
6> replace the entry with the value received for this transmission resource pool;
5> else:
6> add a new entry for the received identity of the transmission resource pool to the tx-PoolMeasToAddModList;
3> if the received measObject includes the ssb-PositionQCL-CellsToRemoveList:
4> for each physCellId included in the ssb-PositionQCL-CellsToRemoveList:
5> remove the entry with the matching physCellId from the ssb-PositionQCL-CellsToAddModList;
3> if the received measObject includes the ssb-PositionQCL-CellsToAddModList:
4> for each physCellId included in the ssb-PositionQCL-CellsToAddModList:
5> if an entry with the matching physCellId exists in the ssb-PositionQCL-CellsToAddModList:
6> replace the entry with the value received for this physCellId;
5> else:
6> add a new entry for the received physCellId to the ssb-PositionQCL-CellsToAddModList;
3> if the received measObject includes the cca-CellsToRemoveList:
4> for each physCellId included in the cca-CellsToRemoveList:
5> remove the entry with the matching physCellId from the cca-CellsToAddModList;
3> if the received measObject includes the cca-CellsToAddModList:
4> for each physCellId included in the cca-CellsToAddModList:
5> if an entry with the matching physCellId exists in the cca-CellsToAddModList:
6> replace the entry with the value received for this physCellId;
5> else:
6> add a new entry for the received physCellId to the cca-CellsToAddModList;
2> else:
3> add a new entry for the received measObject to the measObjectList within VarMeasConfig.

## 5.5.2.6 Reporting configuration removal

The UE shall:
1> for each reportConfigId included in the received reportConfigToRemoveList that is part of the current UE configuration in VarMeasConfig:
2> remove the entry with the matching reportConfigId from the reportConfigList within the VarMeasConfig;
2> remove all measId associated with the reportConfigId from the measIdList within the VarMeasConfig, if any;
2> if a measId is removed from the measIdList:
3> remove the measurement reporting entry for this measId from the VarMeasReportList, if included;
3> stop the periodical reporting timer or timer T321 or timer T322, whichever one is running, and reset the associated information (e.g. timeToTrigger) for this measId.
NOTE: The UE does not consider the message as erroneous if the reportConfigToRemoveList includes any reportConfigId value that is not part of the current UE configuration.

## 5.5.2.7 Reporting configuration addition/modification

The UE shall:
1> for each reportConfigId included in the received reportConfigToAddModList:
2> if an entry with the matching reportConfigId exists in the reportConfigList within the VarMeasConfig, for this entry:
3> reconfigure the entry with the value received for this reportConfig;
3> for each measId associated with this reportConfigId included in the measIdList within the VarMeasConfig, if any:
4> remove the measurement reporting entry for this measId from the VarMeasReportList, if included;
4> stop the periodical reporting timer or timer T321 or timer T322, whichever one is running, and reset the associated information (e.g. timeToTrigger) for this measId;
2> else:
3> add a new entry for the received reportConfig to the reportConfigList within the VarMeasConfig.

## 5.5.2.8 Quantity configuration

The UE shall:
1> for each RAT for which the received quantityConfig includes parameter(s):
2> set the corresponding parameter(s) in quantityConfig within VarMeasConfig to the value of the received quantityConfig parameter(s);
1> for each measId included in the measIdList within VarMeasConfig:
2> remove the measurement reporting entry for this measId from the VarMeasReportList, if included;
2> stop the periodical reporting timer or timer T321 or timer T322, whichever one is running, and reset the associated information (e.g. timeToTrigger) for this measId;
1> for each serving cell configured with a servingCellMO associated with the received quantityConfig:
2> for each configured CSI logged measurement configuration with csi-LoggedMeasurementEventTriggerConfig, if any:
3> reset the associated information (e.g. timeToTrigger) for this CSI logged measurement configuration.

## 5.5.2.9 Measurement gap configuration

The UE shall:
1> if gapFR1 is set to setup:
2> if an FR1 measurement gap configuration configured by gapFR1 is already setup, release the FR1 measurement gap configuration;
2> setup the FR1 measurement gap configuration indicated by the gapFR1 in accordance with the received gapOffset, i.e., the first subframe of each gap occurs at an SFN and subframe meeting the following condition:
SFN mod T = FLOOR(gapOffset/10);
subframe = gapOffset mod 10;
with T = MGRP/10 as defined in TS 38.133 [14];
2> apply the specified timing advance mgta to the gap occurrences calculated above (i.e. the UE starts the measurement mgta ms before the gap subframe occurrences);
1> else if gapFR1 is set to release:
2> release the FR1 measurement gap configuration configured by gapFR1;
1> if gapFR2 is set to setup:
2> if an FR2 measurement gap configuration configured by gapFR2 is already setup, release the FR2 measurement gap configuration;
2> setup the FR2 measurement gap configuration indicated by the gapFR2 in accordance with the received gapOffset, i.e., the first subframe of each gap occurs at an SFN and subframe meeting the following condition:
SFN mod T = FLOOR(gapOffset/10);
subframe = gapOffset mod 10;
with T = MGRP/10 as defined in TS 38.133 [14];
2> apply the specified timing advance mgta to the gap occurrences calculated above (i.e. the UE starts the measurement mgta ms before the gap subframe occurrences);
1> else if gapFR2 is set to release:
2> release the FR2 measurement gap configuration configured by gapFR2;
1> if gapUE is set to setup:
2> if a per UE measurement gap configuration configured by gapUE is already setup, release the per UE measurement gap configuration;
2> setup the per UE measurement gap configuration indicated by the gapUE in accordance with the received gapOffset, i.e., the first subframe of each gap occurs at an SFN and subframe meeting the following condition:
SFN mod T = FLOOR(gapOffset/10);
subframe = gapOffset mod 10;
with T = MGRP/10 as defined in TS 38.133 [14];
2> apply the specified timing advance mgta to the gap occurrences calculated above (i.e. the UE starts the measurement mgta ms before the gap subframe occurrences);
1> else if gapUE is set to release:
2> release the per UE measurement gap configuration configured by gapUE.
1> for each measGapId included in the received gapToReleaseList:
2> release the measurement gap configuration associated with the measGapId;
1> for each measPosPreConfigGapId included in the received posMeasGapPreConfigToReleaseList:
2> release the measurement gap configuration associated with the measPosPreConfigGapId;
1> for each GapConfig received in gapToAddModList:
2> setup measurement gap configuration indicated by the GapConfig in accordance with the received gapOffset, i.e., the first subframe of each gap occurs at an SFN and subframe meeting the following condition:
SFN mod T = FLOOR(gapOffset/10);
subframe = gapOffset mod 10;
with T = MGRP/10 as defined in TS 38.133 [14];
2> apply the specified timing advance mgta to the gap occurrences calculated above (i.e. the UE starts the measurement mgta ms before the gap subframe occurrences);
2> apply the measurement gap as per UE measurement gap, FR1 measurement gap, or FR2 measurement gap according to the gapType indicated by the GapConfig;
2> associate the measurement gap with the measGapId indicated by the GapConfig;
2> if gapSharing in the GapConfig is present:
3> setup the gap sharing configuration for the measurement gap in accordance with the received gapSharing as defined in TS 38.133 [14];
2> else:
3> release the gap sharing configuration (if configured) for the measurement gap;
1> for each PosGapConfig received in PosMeasGapPreConfigToAddModList:
2> if a measurement gap configuration associated with the measPosPreConfigGapId indicated by the PosGapConfig is already setup:
3> release the measurement gap configuration;
2> setup measurement gap configuration indicated by the PosGapConfig in accordance with the received gapOffset, i.e., the first subframe of each gap occurs at an SFN and subframe meeting the following condition:
SFN mod T = FLOOR(gapOffset/10);
subframe = gapOffset mod 10;
with T = MGRP/10 as defined in TS 38.133 [14];
2> apply the specified timing advance mgta to the gap occurrences calculated above (i.e. the UE starts the measurement mgta ms before the gap subframe occurrences);
2> configure the measurement gap as indicated by gapType;
1> for each FR1, FR2, and per UE measurement gap that is setup:
2> if the measurement gap is configured by GapConfig and preConfigInd-r17 in the corresponding GapConfig is present:
3> determine whether the measurement gap is activated or not according to TS 38.133 [14];
2> else if the measurement gap is configured by PosGapConfig:
3> consider the measurement gap to be deactivated;
2> else:
3> consider the measurement gap to be activated.
NOTE 1: For FR2 gap configuration with synchronous CA, for the UE in NE-DC or NR-DC, the SFN and subframe of the serving cell indicated by the refServCellIndicator is used in the gap calculation. Otherwise, the SFN and subframe of a serving cell on FR2 frequency is used in the gap calculation
NOTE 2: For FR1 gap or per UE gap configuration, for the UE in NE-DC or NR-DC, the SFN and subframe of the serving cell indicated by the refServCellIndicator in is used in the gap calculation. Otherwise, the SFN and subframe of the PCell is used in the gap calculation.
NOTE 3: For FR2 gap configuration with asynchronous CA, for the UE in NE-DC or NR-DC, the SFN and subframe of the serving cell indicated by the refServCellIndicator and refFR2ServCellAsyncCA is used in the gap calculation. Otherwise, the SFN and subframe of a serving cell on FR2 frequency indicated by the refFR2ServCellAsyncCA is used in the gap calculation

## 5.5.2.10 Reference signal measurement timing configuration

The UE shall setup the first SS/PBCH block measurement timing configuration (SMTC) in accordance with the received periodicityAndOffset parameter (providing Periodicity and Offset value for the following condition) in the SSB-MTC configuration. The first subframe of each SMTC occasion occurs at an SFN and subframe of the NR SpCell meeting the following condition:
SFN mod T = (FLOOR (Offset/10));
if the Periodicity is larger than sf5:
subframe = Offset mod 10;
else:
subframe = Offset or (Offset +5);
with T = CEIL(Periodicity/10).
If smtc2 is present, for cells indicated in the pci-List parameter in smtc2 in the same MeasObjectNR, the UE shall setup an additional SS/PBCH block measurement timing configuration (SMTC) in accordance with the received periodicity parameter in the smtc2 configuration and use the Offset (derived from parameter periodicityAndOffset) and duration parameter from the smtc1 configuration. The first subframe of each SMTC occasion occurs at an SFN and subframe of the NR SpCell meeting the above condition.
If smtc2-LP is present, for cells indicated in the pci-List parameter in smtc2-LP in the same frequency (for intra frequency cell reselection) or different frequency (for inter frequency cell reselection), the UE shall setup an additional SS/PBCH block measurement timing configuration (SMTC) in accordance with the received periodicity parameter in the smtc2-LP configuration and use the Offset (derived from parameter periodicityAndOffset) and duration parameter from the smtc configuration for that frequency. The first subframe of each SMTC occasion occurs at an SFN and subframe of the NR SpCell or serving cell (for cell reselection) meeting the above condition.
If smtc3list is present, for cells indicated in the pci-List parameter in each SSB-MTC3 element of the list in the same MeasObjectNR, the IAB-MT shall setup an additional SS block measurement timing configuration in accordance with the received periodicityAndOffset parameter (using same condition as smtc1 to identify the SFN and the subframe for SMTC occasion) in each SSB-MTC3 configuration and use the duration and ssb-ToMeasure parameters from each SSB-MTC3 configuration.
If smtc4list is present, for cells indicated in the pci-List parameter in each SSB-MTC4 element of the list in the same MeasObjectNR, the UE shall setup an additional SS/PBCH block measurement timing configuration (SMTC) in accordance with the received offset parameter in each SSB-MTC4 configuration and use the duration parameter and periodicity (derived from parameter periodicityAndOffset) from the smtc1 configuration. The first subframe of each SMTC occasion occurs at an SFN and subframe of the NR serving cell meeting the above condition.
If smtc5list is present, for cells indicated in the pci-List parameter in each SSB-MTC5 element of the list in the same MeasObjectNR, the UE shall setup an additional SS/PBCH block measurement timing configuration (SMTC) in accordance with the received periodicity and offset parameter in each SSB-MTC5 configuration and use the duration parameter from the smtc1 configuration. The first subframe of each SMTC occasion occurs at an SFN and subframe of the NR serving cell meeting the above condition.
If smtc6list is present, when OD-SSB is activated and the serving cell is activated, the UE shall setup SS/PBCH block measurement timing configuration (SMTC) in accordance with the first configured field in smtc6list for serving cell measurements on the corresponding configured measurement object as specified in 5.5.3.1, if the first OD-SSB configuration (with OD-SSB-ConfigId = 0) is activated; the UE shall setup SMTC in accordance with the second configured field in smtc6list for serving cell measurements on the corresponding configured measurement object as specified in 5.5.3.1, if the second OD-SSB configuration (with OD-SSB-ConfigId = 1) is activated and so on. The first subframe of each SMTC occasion occurs at an SFN and subframe of the NR serving cell meeting the above condition.
If smtc7-SSBAdapt is present, the UE shall setup SS/PBCH block measurement timing configuration (SMTC) in accordance with smtc1 or smtc2 (if the serving cell is indicated in the pci-List parameter in smtc2 in the same MeasObjectNR) for serving cell measurements on the corresponding configured measurement object as specified in 5.5.3.1, if lower layer indication for SSB adaptation as defined in 7.3.1.3.10 in TS 38.212 [17], is not received or the received lower layer indication for SSB adaptation indicates the SSB periodicity provided by ssb-periodicityServingCell; the UE shall setup SMTC according to the first configured field in smtc7-SSBAdapt for serving cell measurements on the corresponding configured measurement object as specified in 5.5.3.1, if the received lower layer indication for SSB adaptation indicates the first adaptive SSB periodicity in ssb-BurstPeriodicityList; the UE shall setup SMTC in accordance with the second configured field in smtc7-SSBAdapt for serving cell measurements on the corresponding configured measurement object as specified in 5.5.3.1, if the received lower layer indication for SSB adaptation indicates the second adaptive SSB periodicity in ssb-BurstPeriodicityList. The first subframe of each SMTC occasion occurs at an SFN and subframe of the NR serving cell meeting the above condition.
On the indicated ssbFrequency, the UE shall not consider SS/PBCH block transmission in subframes outside the SMTC occasion for RRM measurements based on SS/PBCH blocks and for RRM measurements based on CSI-RS except for SFTD measurement (see TS 38.133 [14], clause 9.3.8) and for OD-SSB measurements (see TS 38.133 [14], clause 9.17.1).

## 5.5.2.10a RSSI measurement timing configuration

The UE shall setup the RSSI measurement timing configuration (RMTC) in accordance with the received rmtc-Periodicity and, if configured, with rmtc-SubframeOffset i.e. the first symbol of each RMTC occasion occurs at first symbol of an SFN and subframe of the NR SpCell meeting the following condition:
SFN mod T = FLOOR(rmtc-SubframeOffset/10);
subframe = rmtc-SubframeOffset mod 10;
with T = rmtc-Periodicity/10;
On the frequency configured by rmtc-Frequency, the UE shall not consider RSSI measurements outside the configured RMTC occasion which lasts for measDurationSymbols for RSSI and channel occupancy measurements.
The UE derives the RSSI measurement duration from a combination of measDurationSymbols and ref-SCS-CP. At least for RSSI measurement confined within the active DL BWP, the UE performs RSSI measurement using the numerology of the active DL BWP during the derived measurement duration. Otherwise, the numerology used by the UE for measurements is up to UE implementation. If configured, the UE performs RSSI measurements on a bandwidth in accordance with the received rmtc-Bandwidth. If configured, the UE performs RSSI measurements according to the TCI state configured by tci-StateId in the reference BWP configured by ref-BWPId of the reference serving cell configured by ref-ServCellId (see TS 38.133 [14], clause 9.2A.7 and clause 9.3A.8).If the UE has no serving cell in FR2-2 and configured with inter-frequency RSSI measurement in FR2-2, it is up to the UE implementation how to determine the spatial domain filter for the inter-frequency RSSI measurement in FR2-2.

## 5.5.2.11 Measurement gap sharing configuration

The UE shall:
1> if gapSharingFR1 is set to setup:
2> if an FR1 measurement gap sharing configuration configured by gapSharingFR1 is already setup:
3> release the FR1 measurement gap sharing configuration configured by gapSharingFR1;
2> setup the FR1 measurement gap sharing configuration indicated by the measGapSharingConfig in accordance with the received gapSharingFR1 as defined in TS 38.133 [14];
1> else if gapSharingFR1 is set to release:
2> release the FR1 measurement gap sharing configuration configured by gapSharingFR1;
1> if gapSharingFR2 is set to setup:
2> if an FR2 measurement gap sharing configuration configured by gapSharingFR2 is already setup:
3> release the FR2 measurement gap sharing configuration configured by gapSharingFR2;
2> setup the FR2 measurement gap sharing configuration indicated by the measGapSharingConfig in accordance with the received gapSharingFR2 as defined in TS 38.133 [14];
1> else if gapSharingFR2 is set to release:
2> release the FR2 measurement gap sharing configuration configured by gapSharingFR2.
1> if gapSharingUE is set to setup:
2> if a per UE measurement gap sharing configuration configured by gapSharingUE is already setup:
3> release the per UE measurement gap sharing configuration configured by gapSharingUE;
2> setup the per UE measurement gap sharing configuration indicated by the measGapSharingConfig in accordance with the received gapSharingUE as defined in TS 38.133 [14];
1> else if gapSharingUE is set to release:
2> release the per UE measurement gap sharing configuration configured by gapSharingUE.

## 5.5.2.12 Effective measurement window configuration

The UE shall:
1> if effectiveMeasWindowConfig is set to setup:
2> if an effective measurement window configuration is already setup:
3> release the effective measurement window configuration;
2> setup an effective measurement window configuration indicated by the effectiveMeasWindowConfig in accordance with the received windowOffsetPeriodicity (providing periodicity and offset for the following condition), i.e., the first subframe of each window occurs at an SFN and subframe meeting the following condition:
SFN mod T = FLOOR(offset/10);
subframe = offset mod 10;
with T = periodicity/10;
1> else if effectiveMeasWindowConfig is set to release:
2> release the effective measurement window configuration;
NOTE: The SFN and subframe of the PCell is used in the effective measurement window calculation.

