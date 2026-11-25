# TS 38.331 v19.3.0 — 5.5c.2 Release of Network-Side Logged Measurement Configuration

## 5 Procedures



## 5.5c Logged Measurements for Network-Side Data Collection



## 5.5c.2 Release of Network-Side Logged Measurement Configuration



## 5.5c.2.1 General

The purpose of this procedure is to release the logged measurement configuration for network-side data collection.

## 5.5c.2.2 Initiation

Upon receiving csi-LoggedMeasurementConfigToReleaseList, the UE shall:
1> for each CSI logged measurement configuration ID included in csi-LoggedMeasurementConfigToReleaseList associated with a serving cell:
2> if the current UE configuration for the associated serving cell includes a CSI logged measurement configuration with the associated CSI logged measurement configuration ID:
3> release the CSI logged measurement configuration.
NOTE: The UE keeps the logged data for a CSI logged measurement configuration when that configuration is released.

