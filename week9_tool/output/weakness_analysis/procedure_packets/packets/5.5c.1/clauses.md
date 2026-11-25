# TS 38.331 v19.3.0 — 5.5c.1 Logged Measurement Configuration

## 5 Procedures



## 5.5c Logged Measurements for Network-Side Data Collection



## 5.5c.1 Logged Measurement Configuration



## 5.5c.1.1 General

The purpose of this procedure is to configure the UE to perform logging of measurement results while in RRC_CONNECTED. This procedure applies to UEs in RRC_CONNECTED that are capable of logged measurements for network-side data collection.

## 5.5c.1.2 Initiation

NG-RAN initiates the logged measurement configuration procedure to UE in RRC_CONNECTED for a serving cell by sending csi-LoggedMeasurementConfigToAddModList in the csi-MeasConfig of a serving cell.

## 5.5c.1.3 Reception of CSI-LoggedMeasurementConfig by the UE

Upon receiving csi-LoggedMeasurementConfigToAddModList in the csi-MeasConfig of a serving cell, the UE shall:
1> for each CSI logged measurement configuration included in csi-LoggedMeasurementConfigToAddModList:
2> if the current UE configuration for the serving cell includes the CSI logged measurement configuration associated with the given csi-LoggedMeasurementConfigId:
3> modify the CSI logged measurement configuration according to the configuration received in csi-LoggedMeasurementConfigToAddModList;
3> reset the associated information (e.g. timeToTrigger) for the CSI logged measurement configuration with csi-LoggedMeasurementEventTriggerConfig;
NOTE: The UE keeps the logged data for a CSI logged measurement configuration when that configuration is modified.
2> else:
3> add the received CSI logged measurement configuration to the UE configuration;
2> perform measurements logging as specified in 5.5c.3.2.

