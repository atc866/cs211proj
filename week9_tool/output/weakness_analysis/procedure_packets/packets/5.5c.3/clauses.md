# TS 38.331 v19.3.0 — 5.5c.3 Measurements logging

## 5 Procedures



## 5.5c Logged Measurements for Network-Side Data Collection



## 5.5c.3 Measurements logging



## 5.5c.3.1 General

This procedure specifies the logging of available measurements by a UE in RRC_CONNECTED that has a logged measurement configuration for network-side data collection.

## 5.5c.3.2 Initiation

The UE shall:
1> for each CSI logged measurement configuration, perform the logging of measurements for the serving cell where the CSI logged measurement configuration is configured, in accordance with the corresponding CSI logged measurement configuration:
2> if the csi-LoggedMeasurementEventTriggerConfig is not included and the memory for network-side data collection is not full:
3> perform the logging at regular time intervals, according to loggingPeriodicity (if configured) or according to the periodicity of the resources indicated by csi-LoggedResourceConfig in the corresponding CSI logged measurement configuration, if loggingPeriodicity is not configured;
2> if the csi-LoggedMeasurementEventTriggerConfig is included and the memory for network-side data collection is not full:
3> if eventId within csi-LoggedMeasurementEventTriggerConfig is set to eventA1 and the entering condition, as specified in 5.5.4.2, is fulfilled for the serving cell where the CSI logged measurement configuration is configured, for all measurements taken during timeToTrigger defined for this event; or
3> if eventId within csi-LoggedMeasurementEventTriggerConfig is set to eventA2 and the entering condition, as specified in 5.5.4.3, is fulfilled for the serving cell where the CSI logged measurement configuration is configured, for all measurements taken during timeToTrigger defined for this event:
4> perform the logging at regular time intervals, according to loggingPeriodicity (if configured) or according to the periodicity of the resources indicated by csi-LoggedResourceConfig in the corresponding CSI logged measurement configuration, if loggingPeriodicity is not configured;
3> if eventId within csi-LoggedMeasurementEventTriggerConfig is set to eventA1 and the leaving condition, as specified in 5.5.4.2, is fulfilled for the serving cell where the CSI logged measurement configuration is configured, for all measurements taken during timeToTrigger defined for this event; or
3> if eventId within csi-LoggedMeasurementEventTriggerConfig is set to eventA2 and the leaving condition, as specified in 5.5.4.3, is fulfilled for the serving cell where the CSI logged measurement configuration is configured, for all measurements taken during timeToTrigger defined for this event:
4> stop performing the logging for the corresponding CSI logged measurement configuration;
2> when performing the logging:
3> if the cell identity of the serving cell for which the measurements shall be logged, i.e. the serving cell associated with the serving cell configuration for which csi-LoggedMeasurementConfigToAddModList is included, is not included in an entry in csi-LogMeasInfoCellList in VarCSI-LogMeasReport:
4> include an entry in csi-LogMeasInfoCellList within VarCSI-LogMeasReport;
4> set cellId to the global cell identity, if available, otherwise to the physical cell identity and carrier frequency of the serving cell associated with the serving cell configuration for which csi-LoggedMeasurementConfigToAddModList is included;
3> if not already present, include an entry in csi-LogMeasInfoConfigList within VarCSI-LogMeasReport and set refCSI-LoggedMeasurementConfigId to the csi-LoggedMeasurementConfigId associated to the CSI logged measurement configuration;
3> for each CSI logged measurement configuration associated to refCSI-LoggedMeasurementConfigId in csi-LogMeasInfoConfigList in VarCSI-LogMeasReport:
4> for each logging instance:
5> include an entry in csi-LogMeasInfoList and set the csi-RS-MeasResultList and/or SSB-MeasResultList to include the quantities the UE is logging measurements for, upon receiving the quantities from the lower layers;
5> if the time between the measurements that are logged and included in this instance of csi-LogMeasInfoList and the measurements for the previous instance of csi-LogMeasInfoList with the same refCSI-LoggedMeasurementConfigId, for the same serving cell, is longer than the loggingPeriodicity (if configured) or the periodicity of the measurement resources (if the loggingPeriodicity is not configured):
6> set the timeGap to true;
2> when the memory reserved for the logged measurement information for data collection becomes full, stop logging;
2> when the memory reserved for the logged measurement information for data collection is no longer full, resume the procedures for logging.

