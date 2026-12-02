# TS 38.331 v19.3.0 — 5.5a.1 Logged Measurement Configuration

## 5 Procedures



## 5.5a Logged Measurements



## 5.5a.1 Logged Measurement Configuration



## 5.5a.1.1 General

Figure 5.5a.1.1-1: Logged measurement configuration
The purpose of this procedure is to configure the UE to perform logging of measurement results while in RRC_IDLE and RRC_INACTIVE. The procedure applies to logged measurements capable UEs that are in RRC_CONNECTED.
NOTE: NG-RAN may retrieve stored logged measurement information by means of the UE information procedure.

## 5.5a.1.2 Initiation

NG-RAN initiates the logged measurement configuration procedure to UE in RRC_CONNECTED by sending the LoggedMeasurementConfiguration message.

## 5.5a.1.3 Reception of the LoggedMeasurementConfiguration by the UE

Upon receiving the LoggedMeasurementConfiguration message the UE shall:
1> discard the logged measurement configuration as well as the logged measurement information as specified in 5.5a.2;
1> store the received loggingDuration, reportType and areaConfiguration, if included, in VarLogMeasConfig;
1> If the UE is in SNPN access mode:
2> if the LoggedMeasurementConfiguration message includes snpn-ConfigList:
3> set the snpn-ConfigID-List in VarLogMeasReport to include the current registered SNPN identity as well as SNPN identities in snpn-Config-List;
2> else:
3> set the snpn-ConfigID-List in VarLogMeasReport to include the current registered SNPN identity;
1> else if the LoggedMeasurementConfiguration message includes plmn-IdentityList:
2> set plmn-IdentityList in VarLogMeasReport to include the RPLMN as well as the PLMNs included in plmn-IdentityList;
1> else:
2> set plmn-IdentityList in VarLogMeasReport to include the RPLMN;
1> store the received absoluteTimeInfo, traceReference, traceRecordingSessionRef, and tce-Id in VarLogMeasReport;
1> store the received bt-NameList, if included, in VarLogMeasConfig;
1> store the received wlan-NameList, if included, in VarLogMeasConfig;
1> store the received sensor-NameList, if included, in VarLogMeasConfig;
1> start timer T330 with the timer value set to the loggingDuration;
1> store the received sigLoggedMeasType, if included, in VarLogMeasReport;
1> store the received earlyMeasIndication, if included, in VarLogMeasConfig;
1> store the received areaConfigurationNTN-List, if included, in VarLogMeasConfig;

## 5.5a.1.4 T330 expiry

Upon expiry of T330 the UE shall:
1> release VarLogMeasConfig;
The UE is allowed to discard stored logged measurements, i.e. to release VarLogMeasReport, 48 hours after T330 expiry.

