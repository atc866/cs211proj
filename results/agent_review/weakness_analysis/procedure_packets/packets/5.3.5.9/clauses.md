# TS 38.331 v19.3.0 — 5.3.5.9 Other configuration

## 5 Procedures



## 5.3 Connection control



## 5.3.5 RRC reconfiguration



## 5.3.5.1 General

Figure 5.3.5.1-1: RRC reconfiguration, successful
Figure 5.3.5.1-2: RRC reconfiguration, failure
The purpose of this procedure is to modify an RRC connection, e.g. to establish/modify/release RBs/BH RLC channels/Uu Relay RLC channels/PC5 Relay RLC channels, to perform reconfiguration with sync, to setup/modify/release measurements, to add/modify/release SCells and cell groups, to add/modify/release conditional reconfiguration configuration, to add/modify/release LTM configuration, and to add/modify/release MP configuration. As part of the procedure, NAS dedicated information may be transferred from the Network to the UE.
RRC reconfiguration to perform reconfiguration with sync includes, but is not limited to, the following cases:
- reconfiguration with sync and security key refresh, involving RA to the PCell/PSCell, MAC reset, refresh of security and re-establishment of RLC and PDCP triggered by explicit indicators;
- reconfiguration with sync but without security key refresh, involving RA to the PCell/PSCell, MAC reset and RLC re-establishment and PDCP data recovery (for AM DRB or AM MRB) triggered by explicit indicators;
- reconfiguration with sync for DAPS and security key refresh, involving RA to the target PCell, establishment of target MAC, and
- for non-DAPS bearer: refresh of security and re-establishment of RLC and PDCP triggered by explicit indicators;
- for DAPS bearer: establishment of RLC for the target PCell, refresh of security and reconfiguration of PDCP to add the ciphering function, the integrity protection function and ROHC function of the target PCell;
- for SRB: refresh of security and establishment of RLC and PDCP for the target PCell;
- reconfiguration with sync for DAPS but without security key refresh, involving RA to the target PCell, establishment of target MAC, and
- for non-DAPS bearer: RLC re-establishment and PDCP data recovery (for AM DRB or AM MRB) triggered by explicit indicators.
- for DAPS bearer: establishment of RLC for target PCell, reconfiguration of PDCP to add the ciphering function, the integrity protection function and ROHC function of the target PCell;
- for SRB: establishment of RLC and PDCP for the target PCell.
- reconfiguration with sync for direct-to-indirect path switch or indirect-to-indirect path switch, not involving RA at target side, involving re-establishment of PDCP /PDCP data recovery (for AM DRB) triggered by explicit indicators;
- reconfiguration with sync for LTM cell switch, and
- depending on a network indication, involving or not involving security key refresh;
- involving or not involving RA to the target LTM candidate SpCell according to a network indication;
- MAC reset;
- depending on a network indication, involving or not involving re-establishment of RLC and PDCP data recovery (for AM DRB), or re-establishment/release of RLC and re-establishment of PDCP.
In (NG)EN-DC and NR-DC, SRB3 can be used for measurement configuration and reporting, for UE assistance (re-)configuration and reporting for power savings, for IP address (re-)configuration and reporting for IAB-nodes, to (re-)configure MAC, RLC, BAP, physical layer and RLF timers and constants of the SCG configuration, to reconfigure PDCP for DRBs associated with the S-KgNB or SRB3, to reconfigure SDAP for DRBs associated with S-KgNB in NGEN-DC and NR-DC, to add/modify/release conditional PSCell change configuration or subsequent CPAC configuration, and to add/modify/release the LTM configuration associated with the SCG (only in NR-DC), provided that the (re-)configuration does not require any MN involvement, and to transmit RRC messages between the MN and the UE during fast MCG link recovery. In (NG)EN-DC and NR-DC, only measConfig, radioBearerConfig, conditionalReconfiguration, ltm-Config (only in NR-DC), bap-Config, iab-IP-AddressConfigurationList, otherConfig, appLayerMeasConfig and/or secondaryCellGroup are included in RRCReconfiguration received via SRB3, except when RRCReconfiguration is received within DLInformationTransferMRDC.
When a clause of 5.3.5 is executed due to an LTM cell switch execution (i.e., as specified in 5.3.5.18.6) or due to a conditional reconfiguration execution for subsequent CPAC (i.e., as specified in 5.3.5.13.8), every appearance of "the received" before RRCReconfiguration message, before a field name, or before an IE name, refers to the RRCReconfiguration message that the UE applies, as specified in 5.3.5.18.6, 5.3.5.13.8, or the field or IE in that RRCReconfiguration message.

## 5.3.5.9 Other configuration

The UE shall:
1> if the received otherConfig includes the delayBudgetReportingConfig:
2> if delayBudgetReportingConfig is set to setup:
3> consider itself to be configured to send delay budget reports in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to send delay budget reports and stop timer T342, if running.
1> if the received otherConfig includes the overheatingAssistanceConfig:
2> if overheatingAssistanceConfig is set to setup:
3> consider itself to be configured to provide overheating assistance information in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide overheating assistance information and stop timer T345, if running;
1> if the received otherConfig includes the idc-AssistanceConfig:
2> if idc-AssistanceConfig is set to setup:
3> consider itself to be configured to provide IDC assistance information in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide IDC assistance information;
1> if the received otherConfig includes the drx-PreferenceConfig:
2> if drx-PreferenceConfig is set to setup:
3> consider itself to be configured to provide its preference on DRX parameters for power saving for the cell group, and its preference on cell DTX/DRX related parameters for PCell if cell DTX/DRX is configured, in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide its preference on DRX parameters for power saving for the cell group or its preference on cell DTX/DRX related parameters for PCell, and stop timer T346a associated with the cell group, if running;
1> if the received otherConfig includes the maxBW-PreferenceConfig:
2> if maxBW-PreferenceConfig is set to setup:
3> consider itself to be configured to provide its preference on the maximum aggregated bandwidth for power saving for the cell group in accordance with 5.7.4;
3> if otherConfig includes maxBW-PreferenceConfigFR2-2:
4> consider itself to be configured to provide its preference on the maximum aggregated bandwidth for FR2-2 for power saving for the cell group in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide its preference on the maximum aggregated bandwidth for power saving for the cell group and stop timer T346b associated with the cell group, if running;
1> if the received otherConfig includes the maxCC-PreferenceConfig:
2> if maxCC-PreferenceConfig is set to setup:
3> consider itself to be configured to provide its preference on the maximum number of secondary component carriers for power saving for the cell group in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide its preference on the maximum number of secondary component carriers for power saving for the cell group and stop timer T346c associated with the cell group, if running;
1> if the received otherConfig includes the maxMIMO-LayerPreferenceConfig:
2> if maxMIMO-LayerPreferenceConfig is set to setup:
3> consider itself to be configured to provide its preference on the maximum number of MIMO layers for power saving for the cell group in accordance with 5.7.4;
3> if otherConfig includes maxMIMO-LayerPreferenceConfigFR2-2:
4> consider itself to be configured to provide its preference on the maximum number of MIMO layers for FR2-2 for power saving for the cell group in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide its preference on the maximum number of MIMO layers for power saving for the cell group and stop timer T346d associated with the cell group, if running;
1> if the received otherConfig includes the minSchedulingOffsetPreferenceConfig:
2> if minSchedulingOffsetPreferenceConfig is set to setup:
3> consider itself to be configured to provide its preference on the minimum scheduling offset for cross-slot scheduling for power saving for the cell group in accordance with 5.7.4;
3> if otherConfig includes minSchedulingOffsetPreferenceConfigExt:
4> consider itself to be configured to provide its preference on the minimum scheduling offset for 480 kHz SCS and/or 960 kHz SCS for cross-slot scheduling for power saving for the cell group in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide its preference on the minimum scheduling offset for cross-slot scheduling for power saving for the cell group and stop timer T346e associated with the cell group, if running;
1> if the received otherConfig includes the releasePreferenceConfig:
2> if releasePreferenceConfig is set to setup:
3> consider itself to be configured to provide assistance information to transition out of RRC_CONNECTED in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide assistance information to transition out of RRC_CONNECTED and stop timer T346f, if running.
1> if the received otherConfig includes the lpwus-OffsetPreferenceConfig:
2> if lpwus-OffsetPreferenceConfig is set to setup:
3> consider itself to be configured to provide its preference on time offset for LP-WUS monitoring for the cell group in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide its preference on time offset for LP-WUS monitoring for the cell group and stop timer T346p for the cell group, if running;
1> if the received otherConfig includes the obtainCommonLocation:
2> include available detailed location information for any subsequent measurement report or any subsequent RLF report, SCGFailureInformation, successful handover report, and successful PSCell change or addition report (if received for the associated cell group);
NOTE 1: The UE is requested to attempt to have valid detailed location information available whenever sending a measurement report for which it is configured to include available detailed location information. The UE may not succeed e.g. because the user manually disabled the GPS hardware, due to no/poor satellite coverage. Further details, e.g. regarding when to activate GNSS, are up to UE implementation.
1> if the received otherConfig includes the btNameList:
2> if btNameList is set to setup, include available Bluetooth measurement results for any subsequent measurement report or any subsequent RLF report and SCGFailureInformation;
1> if the received otherConfig includes the wlanNameList:
2> if wlanNameList is set to setup, include available WLAN measurement results for any subsequent measurement report or any subsequent RLF report and SCGFailureInformation;
1> if the received otherConfig includes the sensorNameList:
2> if sensorNameList is set to setup, include available Sensor measurement results for any subsequent measurement report or any subsequent RLF report and SCGFailureInformation;
NOTE 2: The UE is requested to attempt to have valid Bluetooth measurements, WLAN measurements and Sensor measurements whenever sending a measurement report for which it is configured to include these measurements. The UE may not succeed e.g. because the user manually disabled the WLAN or Bluetooth or Sensor hardware. Further details, e.g. regarding when to activate WLAN or Bluetooth or Sensor, are up to UE implementation.
1> if the received otherConfig includes the sl-AssistanceConfigNR:
2> consider itself to be configured to provide configured grant assistance information for NR sidelink communication in accordance with 5.7.4;
1> if the received otherConfig includes the assisted-SSB-MTC-MG-Config:
2> if the assisted-SSB-MTC-MG-Config is set to setup:
3> consider itself to be configured to provide closest reference location information for assisted SMTC and measurement gap configuration in RRC_CONNECTED state in accordance with 5.3.5.3 and 5.7.4;
2> else:
3> consider itself not to be configured to provide closest reference location information for assisted SMTC and measurement gap configuration in RRC_CONNECTED state;
1> if the received otherConfig includes the referenceTimePreferenceReporting:
2> consider itself to be configured to provide its preference in being provisioned with reference time information in accordance with 5.7.4;
1> else:
2> consider itself not to be configured to provide its preference in being provisioned with reference time information;
1> if successHO-Config is set to setup:
2> consider itself to be configured to provide the successful handover information in accordance with 5.7.10.6;
1> else:
2> consider itself not to be configured to provide the successful handover information.
1> if sn-initiatedPSCellChange is not included in the received otherConfig and if the successPSCell-Config in the received otherConfig is set to setup:
2> consider itself to be configured by the corresponding cell group to provide the successful PSCell change or addition information in accordance with 5.7.10.7;
1> if sn-initiatedPSCellChange is included in the received otherConfig and if the received otherConfig includes successPSCell-Config set to setup and thresholdPercentageT304-SCG is not included; or
1> if sn-initiatedPSCellChange is included in received otherConfig and successPSCell-Config is already configured for the SCG:
2> consider itself to be configured by the source PSCell to provide the successful PSCell change or addition information in accordance with 5.7.10.7;
1> if successPSCell-Config in the received otherConfig is set to setup and thresholdPercentageT304-SCG is included:
2> consider itself to be configured by the target PSCell to provide the successful PSCell change or addition information in accordance with 5.7.10.7
1> if the successPSCell-Config received in otherConfig is set to release:
2> consider itself not to be configured by the corresponding cell group to provide the successful PSCell change or addition information.
1> if the received otherConfig includes the ul-GapFR2-PreferenceConfig:
2> consider itself to be configured to provide its preference on FR2 UL gap in accordance with 5.7.4;
1> else:
2> consider itself not to be configured to provide its preference on FR2 UL gap;
1> if the received otherConfig includes the musim-GapAssistanceConfig:
2> if musim-GapAssistanceConfig is set to setup:
3> consider itself to be configured to provide MUSIM assistance information for gap preference in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide MUSIM assistance information for gap preference and stop timer T346h, if running;
1> if the received otherConfig includes the musim-LeaveAssistanceConfig:
2> if musim-LeaveAssistanceConfig is set to setup:
3> consider itself to be configured to provide MUSIM assistance information for leaving RRC_CONNECTED in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide MUSIM assistance information for leaving RRC_CONNECTED and stop timer T346g, if running.
1> if the received otherConfig includes the musim-GapPriorityAssistanceConfig:
2> consider itself to be configured to provide MUSIM assistance information for gap(s) priority in accordance with 5.7.4;
1> else:
2> consider itself not to be configured to provide MUSIM assistance information for gap(s) priority;
1> if the received otherConfig includes the musim-CapabilityRestrictionConfig:
2> if musim-CapabilityRestrictionConfig is set to setup:
3> consider itself to be configured to provide MUSIM assistance information for capability restriction in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide MUSIM assistance information for capability restriction and stop timer T348 and T346n, if running;
1> if the received otherConfig includes the rlm-RelaxationReportingConfig:
2> if rlm-RelaxationReportingConfig is set to setup:
3> consider itself to be configured to report the relaxation state of RLM measurements in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to report the relaxation state of RLM measurements and stop timer T346j associated with the cell group, if running;
1> if the received otherConfig includes the bfd-RelaxationReportingConfig:
2> if bfd-RelaxationReportingConfig is set to setup:
3> consider itself to be configured to report the relaxation state of BFD measurements in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to report the relaxation state of BFD measurements and stop timer T346k associated with the cell group, if running;
1> if the received otherConfig includes the scg-DeactivationPreferenceConfig:
2> if the scg-DeactivationPreferenceConfig is set to setup:
3> consider itself to be configured to provide its SCG deactivation preference in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide its SCG deactivation preference and stop timer T346i, if running.
1> if the received otherConfig includes the propDelayDiffReportConfig:
2> if the propDelayDiffReportConfig is set to setup:
3> consider itself to be configured to provide service link propagation delay difference between serving cell and neighbour cell(s) in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide service link propagation delay difference between serving cell and neighbour cell(s).
1> if the received otherConfig includes the rrm-MeasRelaxationReportingConfig:
2> if the rrm-MeasRelaxationReportingConfig is set to setup:
3> consider itself to be configured to report the fulfilment of the criterion for relaxing RRM measurements in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to report the fulfilment of the criterion for relaxing RRM measurements.
1> if the received otherConfig includes the multiRx-PreferenceReportingConfigFR2:
2> if the multiRx-PreferenceReportingConfigFR2 is set to setup:
3> consider itself to be configured to provide its preference on multi-Rx operation for FR2 in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide its preference on multi-Rx operation for FR2 and stop timer T346m, if running.
1> if the received otherConfig includes the aerial-FlightPathAvailabilityConfig:
2> consider itself to be configured to indicate the availability of flight path information in accordance with 5.7.4;
1> if the received otherConfig includes the ul-TrafficInfoReportingConfig:
2> if ul-TrafficInfoReportingConfig is set to setup:
3> consider itself to be configured to provide UL traffic information in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide UL traffic information and stop all instances of timer T346l, if running;
1> if the received otherConfig includes n3c-RelayUE-InfoReportConfig:
2> consider itself to be configured to report relay UE information with non-3GPP connection(s).
1> if the received otherConfig includes gapOccasionCancelRatioReportConfig:
2> if gapOccasionCancelRatioReportConfig is set to setup:
3> consider itself to be configured to provide UE's preference for gap occasion cancellation ratio in accordance with Clause 5.7.4.
2> else:
3> consider itself not to be configured to provide UE's preference for gap occasion cancellation ratio;
3> stop the timer T346o, if running.
1> if the received otherConfig includes dataCollectionPreferenceConfig:
2> if dataCollectionPreferenceConfig is set to setup:
3> consider itself to be configured to provide its preference on being configured with radio measurement resources for UE-side data collection in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide its preference on being configured with radio measurement resources for UE-side data collection;
1> if the received otherConfig includes loggedDataCollectionAssistanceConfig:
2> if loggedDataCollectionAssistanceConfig is set to setup:
3> consider itself to be configured to report assistance information related to logging of radio measurements for network-side data collection in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to report assistance information related to logging of radio measurements for network-side data collection.
1> if the received otherConfig includes fbs-PreferenceReportingConfig:
2> if the fbs-PreferenceReportingConfig is set to setup:
3> consider itself to be configured to provide its preference on L3 fast beam sweeping operation in accordance with 5.7.4;
2> else:
3> consider itself not to be configured to provide its preference on L3 fast beam sweeping operation and stop timer T346q, if running.

