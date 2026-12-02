# TS 38.331 v19.3.0 — 5.3.5.3 Reception of an RRCReconfiguration by the UE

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

## 5.3.5.3 Reception of an RRCReconfiguration by the UE

The UE shall perform the following actions upon reception of the RRCReconfiguration, upon execution of the conditional reconfiguration (CHO, CPA, CPC, or subsequent CPAC), or upon execution of an LTM cell switch:
1> if the RRCReconfiguration is applied due to a conditional reconfiguration execution upon cell selection performed while timer T311 was running, as defined in 5.3.7.3:
2> remove all the entries in the condReconfigList within the MCG and the SCG VarConditionalReconfig except for the entries in which subsequentCondReconfig is present, if any;
1> if the RRCReconfiguration includes the daps-SourceRelease:
2> reset the source MAC and release the source MAC configuration;
2> for each DAPS bearer:
3> release the RLC entity or entities as specified in TS 38.322 [4], clause 5.1.3, and the associated logical channel for the source SpCell;
3> reconfigure the PDCP entity to release DAPS as specified in TS 38.323 [5];
2> for each SRB:
3> release the PDCP entity for the source SpCell;
3> release the RLC entity as specified in TS 38.322 [4], clause 5.1.3, and the associated logical channel for the source SpCell;
2> release the physical channel configuration for the source SpCell;
2> discard the keys used in the source SpCell (the KgNB key, the KRRCenc key, the KRRCint key, the KUPint key and the KUPenc key), if any;
1> if the RRCReconfiguration is received while the timer T348 is running:
2> if the configuration does not exceed UE temporary capability restriction indicated via musim-CapRestriction included in the last transmission of UEAssistanceInformation:
3> stop the timer T348;
1> if the RRCReconfiguration is received via other RAT (i.e., inter-RAT handover to NR):
2> if the RRCReconfiguration does not include the fullConfig and the UE is connected to 5GC (i.e., delta signalling during intra 5GC handover):
3> re-use the source RAT SDAP and PDCP configurations if available (i.e., current SDAP/PDCP configurations for all RBs from source E-UTRA RAT prior to the reception of the inter-RAT HO RRCReconfiguration message);
1> else:
2> if the RRCReconfiguration includes the fullConfig:
3> perform the full configuration procedure as specified in 5.3.5.11;
1> if the RRCReconfiguration includes the masterCellGroup:
2> perform the cell group configuration for the received masterCellGroup according to 5.3.5.5;
1> if the RRCReconfiguration includes the masterKeyUpdate:
2> perform AS security key update procedure as specified in 5.3.5.7;
1> if the RRCReconfiguration includes the sk-Counter:
2> if this RRCReconfiguration message is applied due to an LTM cell switch execution procedure which requires an update of the master security key, according to clause 5.3.5.18.6:
3> perform security key update procedure as specified in 5.3.5.7;
2> else if this RRCReconfiguration message is not applied due to an LTM cell switch execution procedure:
3> perform security key update procedure as specified in 5.3.5.7;
1> if the RRCReconfiguration includes the secondaryCellGroup:
2> perform the cell group configuration for the SCG according to 5.3.5.5;
1> if the RRCReconfiguration includes the mrdc-SecondaryCellGroupConfig:
2> if the mrdc-SecondaryCellGroupConfig is set to setup:
3> if the mrdc-SecondaryCellGroupConfig includes mrdc-ReleaseAndAdd:
4> perform MR-DC release as specified in clause 5.3.5.10;
3> if the received mrdc-SecondaryCellGroup is set to nr-SCG:
4> perform the RRC reconfiguration according to 5.3.5.3 for the RRCReconfiguration message included in nr-SCG;
3> if the received mrdc-SecondaryCellGroup is set to eutra-SCG:
4> perform the RRC connection reconfiguration as specified in TS 36.331 [10], clause 5.3.5.3 for the RRCConnectionReconfiguration message included in eutra-SCG;
2> else (mrdc-SecondaryCellGroupConfig is set to release):
3> perform MR-DC release as specified in clause 5.3.5.10;
NOTE 00: If the UE receives, within an LTM candidate configuration, an mrdc-SecondaryCellGroupConfig set to release even if no SCG is currently configured at the UE, the UE does not consider this as an invalid configuration.
1> if the RRCReconfiguration message includes the radioBearerConfig:
2> perform the radio bearer configuration according to 5.3.5.6;
1> if the RRCReconfiguration message includes the radioBearerConfig2:
2> perform the radio bearer configuration according to 5.3.5.6;
1> if the RRCReconfiguration message includes the measConfig:
2> perform the measurement configuration procedure as specified in 5.5.2;
1> if the RRCReconfiguration message includes the dedicatedNAS-MessageList:
2> forward each element of the dedicatedNAS-MessageList to upper layers in the same order as listed;
1> if the RRCReconfiguration message includes the dedicatedSIB1-Delivery:
2> perform the action upon reception of SIB1 as specified in 5.2.2.4.2;
NOTE 0: If this RRCReconfiguration is associated to the MCG and includes reconfigurationWithSync in spCellConfig and dedicatedSIB1-Delivery, the UE initiates (if needed) the request to acquire required SIBs, according to clause 5.2.2.3.5, only after the random access procedure or the LTM cell switch execution towards the target SpCell is completed.
1> if the RRCReconfiguration message includes the dedicatedSystemInformationDelivery:
2> perform the action upon reception of System Information as specified in 5.2.2.4;
2> if all the SIB(s) and/or posSIB(s) requested in DedicatedSIBRequest message have been acquired:
3> stop timer T350, if running;
1> if the RRCReconfiguration message includes the dedicatedPosSysInfoDelivery:
2> perform the action upon reception of the contained posSIB(s), as specified in clause 5.2.2.4.16;
2> if all the SIB(s) and/or posSIB(s) requested in DedicatedSIBRequest message have been acquired:
3> stop timer T350, if running;
1> if the RRCReconfiguration message includes the otherConfig:
2> perform the other configuration procedure as specified in 5.3.5.9;
1> if the RRCReconfiguration message includes the bap-Config:
2> perform the BAP configuration procedure as specified in 5.3.5.12;
1> if the RRCReconfiguration message includes the iab-IP-AddressConfigurationList:
2> if iab-IP-AddressToReleaseList is included:
3> perform release of IP address as specified in 5.3.5.12a.1.1;
2> if iab-IP-AddressToAddModList is included:
3> perform IAB IP address addition/update as specified in 5.3.5.12a.1.2;
1> if the RRCReconfiguration message includes the conditionalReconfiguration:
2> perform conditional reconfiguration as specified in 5.3.5.13;
1> if the RRCReconfiguration message includes the needForGapsConfigNR:
2> if needForGapsConfigNR is set to setup:
3> consider itself to be configured to provide the measurement gap requirement information of NR target bands;
2> else:
3> consider itself not to be configured to provide the measurement gap requirement information of NR target bands;
1> if the RRCReconfiguration message includes the needForGapNCSG-ConfigNR:
2> if needForGapNCSG-ConfigNR is set to setup:
3> consider itself to be configured to provide the measurement gap and NCSG requirement information of NR target bands;
2> else:
3> consider itself not to be configured to provide the measurement gap and NCSG requirement information of NR target bands;
1> if the RRCReconfiguration message includes the needForGapNCSG-ConfigEUTRA:
2> if needForGapNCSG-ConfigEUTRA is set to setup:
3> consider itself to be configured to provide the measurement gap and NCSG requirement information of E-UTRA target bands;
2> else:
3> consider itself not to be configured to provide the measurement gap and NCSG requirement information of E-UTRA target bands;
1> if the RRCReconfiguration message includes the onDemandSIB-Request:
2> if onDemandSIB-Request is set to setup:
3> consider itself to be configured to request SIB(s) or posSIB(s) in RRC_CONNECTED in accordance with clause 5.2.2.3.5;
2> else:
3> consider itself not to be configured to request SIB(s) or posSIB(s) in RRC_CONNECTED in accordance with clause 5.2.2.3.5;
3> stop timer T350, if running;
1> if the RRCReconfiguration message includes the sl-ConfigDedicatedNR:
2> perform the sidelink dedicated configuration procedure as specified in 5.3.5.14;
NOTE 0a: If the sl-ConfigDedicatedNR was received embedded within an E-UTRA RRCConnectionReconfiguration message, the UE does not build an NR RRCReconfigurationComplete message for the received sl-ConfigDedicatedNR.
1> if the RRCReconfiguration message includes the sl-L2RelayUE-Config:
2> perform the L2 U2N or U2U Relay UE configuration procedure as specified in 5.3.5.15;
1> if the RRCReconfiguration message includes the sl-L2RemoteUE-Config:
2> perform the L2 U2N or U2U Remote UE configuration procedure as specified in 5.3.5.16;
1> if the RRCReconfiguration message includes the dedicatedPagingDelivery:
2> perform the Paging message reception procedure as specified in 5.3.2.3;
1> if the RRCReconfiguration message includes the sl-ConfigDedicatedEUTRA-Info:
2> perform related procedures for V2X sidelink communication in accordance with TS 36.331 [10], clause 5.3.10 and clause 5.5.2;
1> if the RRCReconfiguration message includes the ul-GapFR2-Config:
2> perform the FR2 UL gap configuration procedure as specified in 5.3.5.13c;
1> if the RRCReconfiguration message includes the musim-GapConfig:
2> perform the MUSIM gap configuration procedure as specified in 5.3.5.9a;
1> if the RRCReconfiguration message includes the appLayerMeasConfig:
2> for each application layer measurement configuration with appLayerIdleInactiveConfig configured:
3> if the RPLMN is not included in plmn-IdentityList in VarAppLayerPLMN-ListConfig:
4> forward the measConfigAppLayerId and inform upper layers about the release of the application layer measurement configuration;
4> release the application layer measurement configuration including its fields in the UE variables VarAppLayerIdleConfig and VarAppLayerPLMN-ListConfig;
4> discard any application layer measurement reports which were not yet fully submitted to lower layers for transmission;
4> consider itself not to be configured to send application layer measurement report for the measConfigAppLayerId;
2> if idleInactiveReportAllowed is included in the RRCReconfiguration message:
3> if the UE is configured with at least one application layer measurement configuration with appLayerIdleInactiveConfig configured:
4> initiate the procedure in 5.7.16.2 after the RRCReconfigurationComplete has been transmitted;
2> else:
3> for each application layer measurement configuration with appLayerIdleInactiveConfig configured:
4> forward the measConfigAppLayerId and inform upper layers about the release of the application layer measurement configuration;
4> release the application layer measurement configuration including its fields in the UE variables VarAppLayerIdleConfig and VarAppLayerPLMN-ListConfig;
4> discard any application layer measurement reports which were not yet fully submitted to lower layers for transmission;
4> consider itself not to be configured to send application layer measurement reports for the measConfigAppLayerId;
2> perform the application layer measurement configuration procedure as specified in 5.3.5.13d;
1> if the RRCReconfiguration message includes the ue-TxTEG-RequestUL-TDOA-Config:
2> if ue-TxTEG-RequestUL-TDOA-Config is set to setup:
3> perform the UE positioning assistance information procedure as specified in 5.7.14;
2> else:
3> release the configuration of UE positioning assistance information;
1> if the RRCReconfiguration message includes the aerial-Config:
2> (re)configure the aerial parameters in accordance with the included aerial-Config;
1> if the RRCReconfiguration message includes the sl-IndirectPathAddChange:
2> perform the SL indirect path specific configuration procedure as specified in 5.3.5.17.2.2;
1> if the RRCReconfiguration message includes the n3c-IndirectPathAddChange or n3c-ExtIndirectPathAddChange:
2> perform configuration procedure for the remote UE part of N3C indirect path as specified in 5.3.5.17.3.2;
1> if the RRCReconfiguration message includes the n3c-IndirectPathConfigRelay:
2> perform the configuration procedure for the relay UE part of N3C indirect path as specified in 5.3.5.17.3.3;
1> if the RRCReconfiguration message includes the ltm-Config:
2> if the ltm-Config is set to setup:
3> perform the LTM configuration procedure as specified in 5.3.5.18.1;
2> else:
3> perform the LTM configuration release procedure as specified in clause 5.3.5.18.7;
1> if the RRCReconfiguration message includes the ltm-ConfigNRDC:
2> if the ltm-ConfigNRDC is set to setup:
3> if ltm-ConfigNRDC includes ltm-ConfigurationSCG:
4> perform the LTM configuration procedure as specified in clause 5.3.5.18.1;
3> if ltm-ConfigNRDC includes ltm-SK-CounterConfigToReleaseList:
4> perform the LTM sk-Counter configuration release as specified in clause 5.3.5.18.10;
3> if ltm-ConfigNRDC includes ltm-SK-CounterConfigToAddModList:
4> perform the LTM sk-Counter configuration addition/modification as specified in clause 5.3.5.18.9;
2> else:
3> perform the LTM configuration release procedure as specified in clause 5.3.5.18.7;
1> if the RRCReconfiguration message includes the srs-PosResourceSetAggBW-CombinationList:
2> if srs-PosResourceSetAggBW-CombinationList is set to setup:
3> perform the SRS for positioning transmission using bandwidth aggregation provided in configuration SRS-PosResourceSetLinkedForAggBW as specified in TS 38.211 [16];
2> else:
3> release all the configuration of SRS-PosResourceSetLinkedForAggBW;
1> set the content of the RRCReconfigurationComplete message as follows:
2> if the RRCReconfiguration includes the masterCellGroup containing the reportUplinkTxDirectCurrent:
3> include the uplinkTxDirectCurrentList for each MCG serving cell with UL;
3> include uplinkDirectCurrentBWP-SUL for each MCG serving cell configured with SUL carrier, if any, within the uplinkTxDirectCurrentList;
2> if the RRCReconfiguration includes the masterCellGroup containing the reportUplinkTxDirectCurrentTwoCarrier:
3> include in the uplinkTxDirectCurrentTwoCarrierList the list of uplink Tx DC locations for the configured intra-band uplink carrier aggregation in the MCG;
2> if the RRCReconfiguration includes the masterCellGroup containing the reportUplinkTxDirectCurrentMoreCarrier:
3> include in the uplinkTxDirectCurrentMoreCarrierList the list of uplink Tx DC locations for the configured intra-band uplink carrier aggregation in the MCG;
2> if the RRCReconfiguration includes the secondaryCellGroup containing the reportUplinkTxDirectCurrent:
3> include the uplinkTxDirectCurrentList for each SCG serving cell with UL;
3> include uplinkDirectCurrentBWP-SUL for each SCG serving cell configured with SUL carrier, if any, within the uplinkTxDirectCurrentList;
2> if the RRCReconfiguration includes the secondaryCellGroup containing the reportUplinkTxDirectCurrentTwoCarrier:
3> include in the uplinkTxDirectCurrentTwoCarrierList the list of uplink Tx DC locations for the configured intra-band uplink carrier aggregation in the SCG;
2> if the RRCReconfiguration includes the secondaryCellGroup containing the reportUplinkTxDirectCurrentMoreCarrier:
3> include in the uplinkTxDirectCurrentMoreCarrierList the list of uplink Tx DC locations for the configured intra-band uplink carrier aggregation in the SCG;
NOTE 0b: The UE does not expect that the reportUplinkTxDirectCurrentTwoCarrier or reportUplinkTxDirectCurrentMoreCarrier is received in both masterCellGroup and in secondaryCellGroup. Network only configures at most one of reportUplinkTxDirectCurrent, reportUplinkTxDirectCurrentTwoCarrier or reportUplinkTxDirectCurrentMoreCarrier in one RRC message.
2> if the RRCReconfiguration message includes the mrdc-SecondaryCellGroupConfig with mrdc-SecondaryCellGroup set to eutra-SCG:
3> include in the eutra-SCG-Response the E-UTRA RRCConnectionReconfigurationComplete message in accordance with TS 36.331 [10] clause 5.3.5.3;
2> if the RRCReconfiguration message includes the mrdc-SecondaryCellGroupConfig with mrdc-SecondaryCellGroup set to nr-SCG:
3> include in the nr-SCG-Response the SCG RRCReconfigurationComplete message;
3> if the RRCReconfiguration message is applied due to conditional reconfiguration execution and the RRCReconfiguration message does not include the reconfigurationWithSync in the masterCellGroup:
4> include in the selectedCondRRCReconfig the condReconfigId for the selected cell of conditional reconfiguration execution;
4> if a new sk-Counter value has been selected due to the conditional reconfiguration execution for subsequent CPAC:
5> include selectedSK-Counter and set its value to the selected sk-Counter value;
3> if the RRCReconfiguration message is applied due to conditional reconfiguration execution and condExecutionCondPSCell is configured for the selected PSCell:
4> include in the selectedPSCellForCHO-WithSCG and set it to the information of the selected PSCell;
2> if the RRCReconfiguration includes the reconfigurationWithSync in spCellConfig of an MCG:
3> if the UE has logged measurements available for NR and if the RPLMN is included in plmn-IdentityList stored in VarLogMeasReport; or
3> if the UE has logged measurements available for NR and if the current registered SNPN identity is included in snpn-ConfigID-List stored in the VarLogMeasReport:
4> include the logMeasAvailable in the RRCReconfigurationComplete message;
4> if Bluetooth measurement results are included in the logged measurements the UE has available for NR:
5> include the logMeasAvailableBT in the RRCReconfigurationComplete message;
4> if WLAN measurement results are included in the logged measurements the UE has available for NR:
5> include the logMeasAvailableWLAN in the RRCReconfigurationComplete message;
3> if the sigLoggedMeasType in VarLogMeasReport is included; or
3> if the UE supports the override protection of the signalling based logged MDT for inter-RAT (i.e. LTE to NR), and if the sigLoggedMeasType in VarLogMeasReport of TS 36.331 [10] is included:
4> if T330 timer is running (associated to the logged measurement configuration for NR or for LTE):
5> set sigLogMeasConfigAvailable to true in the RRCReconfigurationComplete message;
4> else:
5> if the UE has logged measurements in VarLogMeasReport or in VarLogMeasReport of TS 36.331 [10]:
6> set sigLogMeasConfigAvailable to false in the RRCReconfigurationComplete message;
3> if the UE has connection establishment failure or connection resume failure information available in VarConnEstFailReport or VarConnEstFailReportList and if the RPLMN is equal to plmn-Identity stored in VarConnEstFailReport or in at least one of the entries of VarConnEstFailReportList; or
3> if the UE has connection establishment failure information or connection resume failure information available in VarConnEstFailReport or VarConnEstFailReportList and if the registered SNPN identity is equal to snpn-Identity in networkIdentity stored in VarConnEstFailReport or any entry of VarConnEstFailReportList:
4> include connEstFailInfoAvailable in the RRCReconfigurationComplete message;
3> if the UE has radio link failure or handover failure information available in VarRLF-Report and if the RPLMN is included in plmn-IdentityList stored in VarRLF-Report; or
3> if the UE has radio link failure or handover failure information available in VarRLF-Report of TS 36.331 [10] and if the UE is capable of cross-RAT RLF reporting and if the RPLMN is included in plmn-IdentityList stored in VarRLF-Report of TS 36.331 [10]; or
3> if the UE has radio link failure or handover failure information available in VarRLF-Report and if the current registered SNPN identity is included in snpn-IdentityList stored in VarRLF-Report:
4> include rlf-InfoAvailable in the RRCReconfigurationComplete message;
3> if the UE was configured with successHO-Config when connected to the source PCell:
4> if the applied RRCReconfiguration is not due to a conditional reconfiguration execution upon cell selection performed while timer T311 was running, as defined in 5.3.7.3, and the applied RRCReconfiguration is not due to an MCG LTM cell switch execution upon cell selection performed while timer T311 was running, as defined in 5.3.7.3; or
4> if the applied RRCReconfiguration is not received when T316 was running:
5> perform the actions for the successful handover report determination as specified in clause 5.7.10.6, upon successfully completing the Random Access procedure triggered for the reconfigurationWithSync in spCellConfig of the MCG, or upon an indication from lower layer that the MCG LTM cell switch execution has been successfully completed;
4> if applied RRCReconfiguration is received when T316 was running:
5> release successHO-Config configured by the source PCell and thresholdPercentageT304 if configured by the target PCell;
3> if the UE has successful handover information available in VarSuccessHO-Report and if the RPLMN is included in plmn-IdentityList stored in VarSuccessHO-Report; or
3> if the UE has successful handover information available in VarSuccessHO-Report and if the current registered SNPN identity is included in snpn-IdentityList stored in the VarSuccessHO-Report:
4> include successHO-InfoAvailable in the RRCReconfigurationComplete message;
3> release successPSCell-Config configured by the source PCell, if available;
3> if the UE has successful PSCell change or addition information available in VarSuccessPSCell-Report and if the RPLMN is included in plmn-IdentityList stored in VarSuccessPSCell-Report; or
3> if the UE has successful PSCell change or addition information available in VarSuccessPSCell-Report and if the current registered SNPN identity is included in snpn-IdentityList stored in the VarSuccessPSCell-Report:
4> include successPSCell-InfoAvailable in the RRCReconfigurationComplete message;
3> if the RRCReconfiguration includes retainLoggedMeasurements:
4> if the UE has logged measurement entries available in VarCSI-LogMeasReport:
5> include csi-LogMeasAvailable in the RRCReconfigurationComplete message;
3> else:
4> discard the logged measurement entries and entries associated with configuration and cell information included in VarCSI-LogMeasReport, if any;
2> if the RRCReconfiguration message was received via SRB1, but not within mrdc-SecondaryCellGroup or E-UTRA RRCConnectionReconfiguration or E-UTRA RRCConnectionResume:
3> if the UE is configured to provide the measurement gap requirement information of NR target bands:
4> if the RRCReconfiguration message includes the needForGapsConfigNR; or
4> if the NeedForGapsInfoNR information is changed compared to last time the UE reported this information; or
4> if the RRCReconfiguration message includes the needForInterruptionConfigNR and set it to enabled; or
4> if the needForInterruptionConfigNR is enabled and the NeedForInterruptionInfoNR information is changed compared to last time the UE reported this information:
5> include the NeedForGapsInfoNR and set the contents as follows:
6> include intraFreq-needForGap and set the gap requirement information of intra-frequency measurement for each NR serving cell;
6> if requestedTargetBandFilterNR is configured:
7> for each supported NR band that is also included in requestedTargetBandFilterNR, include an entry in interFreq-needForGap and set the gap requirement information for that band;
6> else:
7> include an entry in interFreq-needForGap and set the corresponding gap requirement information for each supported NR band;
5> if the needForInterruptionConfigNR is enabled:
6> include the needForInterruptionInfoNR and set the contents as follows:
7> include intraFreq-needForInterruption with the same number of entries, and listed in the same order, as in intraFreq-needForGap;
7> for each entry in intraFreq-needForInterruption:
8> include interruptionIndication and set the interruption requirement information if the corresponding entry in intraFreq-needForGap is set to no-gap;
7> include interFreq-needForInterruption with the same number of entries, and listed in the same order, as in interFreq-needForGap;
7> for each entry in interFreq-needForInterruption:
8> include interruptionIndication and set the interruption requirement information if the corresponding entry in interFreq-needForGap is set to no-gap;
3> if the UE is configured to provide the measurement gap and NCSG requirement information of NR target bands:
4> if the RRCReconfiguration message includes the needForGapNCSG-ConfigNR; or
4> if the needForGapNCSG-InfoNR information is changed compared to last time the UE reported this information:
5> include the NeedForGapNCSG-InfoNR and set the contents as follows:
6> include intraFreq-needForNCSG and set the gap and NCSG requirement information of intra-frequency measurement for each NR serving cell;
6> if requestedTargetBandFilterNCSG-NR is configured:
7> for each supported NR band included in requestedTargetBandFilterNCSG-NR, include an entry in interFreq-needForNCSG and set the NCSG requirement information for that band;
6> else:
7> include an entry for each supported NR band in interFreq-needForNCSG and set the corresponding NCSG requirement information;
3> if the UE is configured to provide the measurement gap and NCSG requirement information of E-UTRA target bands:
4> if the RRCReconfiguration message includes the needForGapNCSG-ConfigEUTRA; or
4> if the needForGapNCSG-InfoEUTRA information is changed compared to last time the UE reported this information:
5> include the NeedForGapNCSG-InfoEUTRA and set the contents as follows:
6> if requestedTargetBandFilterNCSG-EUTRA is configured, for each supported E-UTRA band included in requestedTargetBandFilterNCSG-EUTRA, include an entry in needForNCSG-EUTRA and set the NCSG requirement information for that band; otherwise, include an entry for each supported E-UTRA band in needForNCSG-EUTRA and set the corresponding NCSG requirement information;
3> if the UE supports successful handover report for MCG LTM cell switch and if the UE has successful handover information available in VarSuccessHO-Report and if the RPLMN is included in plmn-IdentityList stored in VarSuccessHO-Report and if the UE has not previously sent successHO-InfoAvailable for the current content of VarSuccessHO-Report since the UE entered the serving cell in RRC_CONNECTED state; or
3> if the UE supports successful handover report for MCG LTM cell switch and if the UE has successful handover information available in VarSuccessHO-Report and if the current registered SNPN identity is included in snpn-IdentityList stored in the VarSuccessHO-Report and if the UE has not previously sent successHO-InfoAvailable for the current content of VarSuccessHO-Report since the UE entered the serving cell in RRC_CONNECTED state:
4> include successHO-InfoAvailable in the RRCReconfigurationComplete message;
2> if the UE has (updated) flight path information available:
3> if the UE had not provided a flight path information since last entering RRC_CONNECTED state; or
3> if at least one waypoint or a timestamp corresponding to a waypoint location that was not previously provided since last entering RRC_CONNECTED state is available; or
3> if at least one upcoming waypoint or a timestamp corresponding to a waypoint location that was previously provided since last entering RRC_CONNECTED state is to be removed; or
3> if flightPathUpdateDistanceThr is configured and, for at least one waypoint, the 3D distance between the previously provided location and the new location is more than the distance threshold configured by flightPathUpdateDistanceThr; or
3> if flightPathUpdateTimeThr is configured and, for at least one waypoint, the time difference between the previously provided timestamp and the new timestamp, if available, is more than the time threshold configured by flightPathUpdateTimeThr:
4> include flightPathInfoAvailable;
NOTE 0c: If neither flightPathUpdateDistanceThr nor flightPathUpdateTimeThr is configured, it is up to UE implementation whether to include flightPathInfoAvailable when updated flight path information is available.
2> if the UE has at least one stored application layer measurement configuration with appLayerIdleInactiveConfig configured which has not been successfully transmitted since entering RRC_CONNECTED state:
3> include measConfigReportAppLayerAvailable;
2> if this RRCReconfiguration message is applied due to an LTM cell switch execution procedure according to clause 5.3.5.18.6:
3> include in the appliedLTM-CandidateId the LTM-CandidateId of the applied LTM candidate configuration;
3> if this RRCReconfiguration message was received via SRB1 but not within the nr-SCG within mrdc-SecondaryCellGroup:
4> if a new sk-Counter value has been selected due to the LTM cell switch execution procedure as specified in 5.3.5.18.6:
5> include selectedSK-Counter and set its value to the selected sk-Counter value;
2> if the UE is configured in this RRCReconfiguration message to provide closest reference location information for assisted SMTC and measurement gap configuration in RRC_CONNECTED state, if location information is available:
3> set assisted-SSB-MTC-MG-Report with an indication of the closest reference locations to the current UE’s position determined by closestLocsToReport;
2> if, for at least one serving cell, the RRCReconfiguration message includes in csi-ReportConfigToAddModList at least one CSI-ReportConfig including csi-InferencePrediction, or, if disableApplicabilityCSI-ReportConfig in applicabilityReportConfig is not configured, including configurationForBM-PredictionAndDataCollection with reportQuantity-r19 set to p-CRI or p-SSB-Index or p-CRI-RSRP or p-SSB-Index-RSRP; or
2> if the RRCReconfiguration message includes at least one entry in applicabilityConfigToAddModList within applicabilityReportConfig; or
2> if, for at least one serving cell, the UE is configured with at least one reportConfigId associated to a CSI-ReportConfig including csi-InferencePrediction, or, if disableApplicabilityCSI-ReportConfig in applicabilityReportConfig is not configured, including configurationForBM-PredictionAndDataCollection with reportQuantity-r19 set to p-CRI or p-SSB-Index or p-CRI-RSRP or p-SSB-Index-RSRP, for which the applicability status has changed since the last transmission of a message containing applicabilityReportList (in RRCReconfigurationComplete or in UEAssistanceInformation or in RRCResumeComplete); or
2> if the UE is configured with at least one ApplicabilitySetConfigCSI configuration for which the applicability status has changed since the last transmission of a message containing applicabilityReportList (either in RRCReconfigurationComplete or in UEAssistanceInformation):
3> for each serving cell associated with any of the configurations above, include an entry in the applicabilityReportList and set the content as follows:
4> set the applicabilityCellId to the serving cell index of the cell;
4> for each configured reportConfigId associated to a CSI-ReportConfig including csi-InferencePrediction, or, if disableApplicabilityCSI-ReportConfig in applicabilityReportConfig is not configured, including configurationForBM-PredictionAndDataCollection with reportQuantity-r19 set to p-CRI or p-SSB-Index or p-CRI-RSRP or p-SSB-Index-RSRP, that is included in the RRCReconfiguration message or for which the applicability status has changed since the last transmission of a message containing applicabilityReportList (in RRCReconfigurationComplete or in UEAssistanceInformation or in RRCResumeComplete):
5> include an entry in the applicabilityInfoReportList and set the content as follows:
6> set the csi-ReportConfigId within applicabilityInfoReportId to the corresponding reportConfigId;
6> set the applicabilityStatus to the applicability status of the configuration corresponding to the applicabilityInfoReportId;
6> if the applicabilityStatus is set to inapplicable:
7> if the UE prefers to release the concerned CSI-ReportConfig, include releaseConfigurationPreference;
4> for each ApplicabilitySetConfigCSI configuration stored at the UE, associated with the concerned serving cell, that is included in the RRCReconfiguration message or for which the applicability status has changed since the last transmission of a message containing applicabilityReportList (either in RRCReconfigurationComplete or in UEAssistanceInformation):
5> include an entry in the applicabilityInfoReportList and set the content as follows:
6> set the applicabilitySetId within applicabilityInfoReportId to the corresponding applicabilitySetConfigId;
6> set the applicabilityStatus to the applicability status of the configuration corresponding to the applicabilityInfoReportId;
6> if the applicabilityStatus is set to inapplicable:
7> if the UE prefers to release the concerned configuration, include releaseConfigurationPreference;
1> if the UE is configured with E-UTRA nr-SecondaryCellGroupConfig (UE in (NG)EN-DC):
2> if the RRCReconfiguration message was received via E-UTRA SRB1 as specified in TS 36.331 [10]; or
2> if the RRCReconfiguration message was received via E-UTRA RRC message RRCConnectionReconfiguration within MobilityFromNRCommand (handover from NR standalone to (NG)EN-DC);
3> if the RRCReconfiguration is applied due to a conditional reconfiguration execution for CPC which is configured via conditionalReconfiguration contained in nr-SecondaryCellGroupConfig specified in TS 36.331 [10]:
4> submit the RRCReconfigurationComplete message via the E-UTRA MCG embedded in E-UTRA RRC message ULInformationTransferMRDC as specified in TS 36.331 [10], clause 5.6.2a.
3> else if the RRCReconfiguration message was included in E-UTRA RRCConnectionResume message:
4> submit the RRCReconfigurationComplete message via E-UTRA embedded in E-UTRA RRC message RRCConnectionResumeComplete as specified in TS 36.331 [10], clause 5.3.3.4a;
3> else:
4> submit the RRCReconfigurationComplete via E-UTRA embedded in E-UTRA RRC message RRCConnectionReconfigurationComplete as specified in TS 36.331 [10], clause 5.3.5.3/5.3.5.4/5.4.2.3;
3> if the scg-State is not included in the E-UTRA message (RRCConnectionReconfiguration or RRCConnectionResume) containing the RRCReconfiguration message:
4> perform SCG activation as specified in 5.3.5.13a;
4> if reconfigurationWithSync was included in spCellConfig of an SCG:
5> initiate the Random Access procedure on the PSCell, as specified in TS 38.321 [3];
4> else if the SCG was deactivated before the reception of the E-UTRA RRC message containing the RRCReconfiguration message:
5> if bfd-and-RLM was not configured to true before the reception of the E-UTRA RRCConnectionReconfiguration or RRCConnectionResume message containing the RRCReconfiguration message or if lower layers indicate that a Random Access procedure is needed for SCG activation:
6> initiate the Random Access procedure on the SpCell, as specified in TS 38.321 [3];
5> else the procedure ends;
4> else the procedure ends;
3> else:
4> perform SCG deactivation as specified in 5.3.5.13b;
4> the procedure ends;
2> if the RRCReconfiguration message was received within nr-SecondaryCellGroupConfig in RRCConnectionReconfiguration message received via SRB3 within DLInformationTransferMRDC:
3> submit the RRCReconfigurationComplete via E-UTRA embedded in E-UTRA RRC message RRCConnectionReconfigurationComplete as specified in TS 36.331 [10], clause 5.3.5.3/5.3.5.4;
3> if the scg-State is not included in the RRCConnectionReconfiguration:
4> if reconfigurationWithSync was included in spCellConfig of an SCG:
5> initiate the Random Access procedure on the SpCell, as specified in TS 38.321 [3];
4> else the procedure ends;
3> else:
4> perform SCG deactivation as specified in 5.3.5.13b;
4> the procedure ends;
NOTE 1: The order the UE sends the RRCConnectionReconfigurationComplete message and performs the Random Access procedure towards the SCG is left to UE implementation.
2> else (RRCReconfiguration was received via SRB3) but not within DLInformationTransferMRDC:
3> submit the RRCReconfigurationComplete message via SRB3 to lower layers for transmission using the new configuration;
NOTE 2: In (NG)EN-DC and NR-DC, in the case RRCReconfiguration is received via SRB1 or within DLInformationTransferMRDC via SRB3, the random access is triggered by RRC layer itself as there is not necessarily other UL transmission. In the case RRCReconfiguration is received via SRB3 but not within DLInformationTransferMRDC, the random access is triggered by the MAC layer due to arrival of RRCReconfigurationComplete.
1> else if the RRCReconfiguration message was received via SRB1 within the nr-SCG within mrdc-SecondaryCellGroup (UE in NR-DC, mrdc-SecondaryCellGroup was received in RRCReconfiguration or RRCResume via SRB1):
2> if the RRCReconfiguration is applied due to a conditional reconfiguration execution for CPC or subsequent CPAC which is configured via conditionalReconfiguration contained in nr-SCG within mrdc-SecondaryCellGroup; or
2> if the RRCReconfiguration is applied due to an LTM cell switch execution and is configured via an LTM-Config IE contained in nr-SCG within mrdc-SecondaryCellGroup:
3> submit the RRCReconfigurationComplete message via SRB1 embedded in NR RRC message ULInformationTransferMRDC as specified in clause 5.7.2a.3.
2> if the scg-State is not included in the RRCReconfiguration or RRCResume message containing the RRCReconfiguration message:
3> perform SCG activation as specified in 5.3.5.13a;
3> if reconfigurationWithSync was included in spCellConfig in nr-SCG:
4> if the RRCReconfiguration message is not applied due to an LTM cell switch execution for which lower layer indicate to skip the Random Access procedure:
5> initiate the Random Access procedure on the PSCell, as specified in TS 38.321 [3];
4> if the UE was configured with successPSCell-Config when connected to the source PSCell (for PSCell change) or to the PCell (for PSCell addition or change):
5> perform the actions for the successful PSCell change or addition report determination as specified in clause 5.7.10.7, upon successfully completing the Random Access procedure triggered for the reconfigurationWithSync in spCellConfig of the SCG;
3> else if the SCG was deactivated before the reception of the NR RRC message containing the RRCReconfiguration message:
4> if bfd-and-RLM was not configured to true before the reception of the RRCReconfiguration or RRCResume message containing the RRCReconfiguration message; or
4> if lower layers indicate that a Random Access procedure is needed for SCG activation:
5> initiate the Random Access procedure on the PSCell, as specified in TS 38.321 [3];
4> else the procedure ends;
3> else the procedure ends;
2> else
3> perform SCG deactivation as specified in 5.3.5.13b;
3> if reconfigurationWithSync was included in spCellConfig in nr-SCG:
4> release successPSCell-Config configured by the source PSCell, if available;
3> the procedure ends;
NOTE 2a: The order in which the UE sends the RRCReconfigurationComplete message and performs the Random Access procedure towards the SCG is left to UE implementation.
1> else if the RRCReconfiguration message was received via SRB3 (UE in NR-DC):
2> if the RRCReconfiguration message was received within DLInformationTransferMRDC:
3> if the RRCReconfiguration message was received within the nr-SCG within mrdc-SecondaryCellGroup (NR SCG RRC Reconfiguration):
4> if the scg-State is not included in the RRCReconfiguration message containing the RRCReconfiguration message:
5> if reconfigurationWithSync was included in spCellConfig in nr-SCG:
6> initiate the Random Access procedure on the PSCell, as specified in TS 38.321 [3];
6> if the UE was configured with successPSCell-Config when connected to the source PSCell (for PSCell change) or to the PCell (for PSCell addition or change):
7> perform the actions for the successful PSCell change report determination as specified in clause 5.7.10.7, upon successfully completing the Random Access procedure triggered for the reconfigurationWithSync in spCellConfig of the SCG;
5> else:
6> the procedure ends;
4> else:
5> perform SCG deactivation as specified in 5.3.5.13b;
5> if reconfigurationWithSync was included in spCellConfig in nr-SCG:
6> release successPSCell-Config configured by the source PSCell, if available;
5> the procedure ends;
3> else:
4> if the RRCReconfiguration does not include the mrdc-SecondaryCellGroupConfig:
5> if the RRCReconfiguration includes the scg-State:
6> perform SCG deactivation as specified in 5.3.5.13b;
4> submit the RRCReconfigurationComplete message via SRB1 to lower layers for transmission using the new configuration;
2> else:
3> if the RRCReconfiguration includes the reconfigurationWithSync in spCellConfig for the SCG; and
3> if the UE was configured with successPSCell-Config when connected to the source PSCell (for PSCell change):
4> perform the actions for the successful PSCell change report determination as specified in clause 5.7.10.7, upon successfully completing the Random Access procedure triggered for the reconfigurationWithSync in spCellConfig of the SCG;
3> if the UE has successful PSCell change or addition information available in VarSuccessPSCell-Report and if the RPLMN is included in plmn-IdentityList stored in VarSuccessPSCell-Report; or
3> if the UE has successful PSCell change or addition information available in VarSuccessPSCell-Report and if the current registered SNPN identity is included in snpn-IdentityList stored in the VarSuccessPSCell-Report:
4> include successPSCell-InfoAvailable in the RRCReconfigurationComplete message;
3> submit the RRCReconfigurationComplete message via SRB3 to lower layers for transmission using the new configuration;
1> else (RRCReconfiguration was received via SRB1):
2> if the UE is in NR-DC and;
2> if the RRCReconfiguration does not include the mrdc-SecondaryCellGroupConfig:
3> if the RRCReconfiguration includes the scg-State:
4> perform SCG deactivation as specified in 5.3.5.13b;
3> else:
4> perform SCG activation without SN message as specified in 5.3.5.13b1;
2> if the reconfigurationWithSync was included in spCellConfig of an MCG:
3> if ta-Report or ta-ReportATG is configured with value enabled and the UE supports TA reporting:
4> indicate TA report initiation to lower layers;
2> submit the RRCReconfigurationComplete message via SRB1 to lower layers for transmission using the new configuration;
2> if this is the first RRCReconfiguration message after successful completion of the RRC re-establishment procedure:
3> resume SRB2, SRB4, SRB6, DRBs, multicast MRB, and BH RLC channels for IAB-MT, and Uu Relay RLC channels for L2 U2N Relay UE in case of single hop or for L2 Last U2N Relay UE, that are suspended;
1> if sl-IndirectPathAddChange was included in RRCReconfiguration message:
2> if SRB1 is configured as split SRB and pdcp-Duplication is configured:
3> when successfully sending RRCReconfigurationComplete message via SL indirect path (i.e., PC5 RLC acknowledgement is received from target L2 U2N Relay UE):
4> stop timer T421;
2> else (i.e. split SRB1 with duplication is not configured):
3> when receiving RRCReconfigurationCompleteSidelink message from target L2 U2N Relay UE:
4> stop timer T421;
1> if reconfigurationWithSync was included in spCellConfig of an MCG or SCG and when MAC of an NR cell group successfully completes a Random Access procedure triggered above; or,
1> if sl-PathSwitchConfig was included in reconfigurationWithSync included in spCellConfig of an MCG, and when successfully sending RRCReconfigurationComplete message (i.e., PC5 RLC acknowledgement is received from target L2 U2N Relay UE); or,
1> if rach-LessHO was included in reconfigurationWithSync included in spCellConfig of an MCG, and upon indication from lower layers that the RACH-less handover has been successfully completed; or,
1> if reconfigurationWithSync was included in spCellConfig of an MCG or SCG and the RRCReconfiguration message is applied due to an LTM cell switch execution and upon an indication from lower layer that the LTM cell switch execution has been successfully completed:
2> stop timer T304 for that cell group if running;
2> if rach-LessHO was included in reconfigurationWithSync included in spCellConfig of an MCG, and upon indication from lower layers that the RACH-less handover has been successfully completed; or,
2> if reconfigurationWithSync was included in spCellConfig of an MCG or SCG and the RRCReconfiguration message is applied due to an LTM cell switch execution and upon an indication from lower layer that the LTM cell switch execution has been successfully completed:
3> release dedicated preambles provided in rach-ConfigDedicated within reconfigurationWithSync, if configured;
3> release dedicated msgA PUSCH resources provided in rach-ConfigDedicated within reconfigurationWithSync, if configured;
3> release the scheduling request configuration and scheduling resources configuration provided in ltm-SchedulingRequestInfo within reconfigurationWithSync, if configured;
2> if sl-PathSwitchConfig was included in reconfigurationWithSync:
3> if the sl-IndirectPathMaintain is not included in reconfigurationWithSync:
4> stop timer T420;
4> release all radio resources, including release of the RLC entities and the MAC configuration at the source side;
4> reset MAC used in the source cell;
3> else (sl-IndirectPathMaintain is included):
4> release radio resources on the direct path, including release of the RLC entities and the MAC configuration;
4> reset MAC used in the source cell;
2> if rach-LessHO was included in reconfigurationWithSync and cg-RRC-Configuration was configured:
3> release the uplink grant configured for RACH-less handover;
NOTE 2b: PDCP and SDAP configured by the source prior to the path switch that are reconfigured and re-used by target when delta signalling is used, are not released as part of this procedure.
2> stop timer T310 for source SpCell if running;
2> apply the parts of the CSI reporting configuration, the scheduling request configuration and the sounding RS configuration that do not require the UE to know the SFN of the respective target SpCell, if any;
2> apply the parts of the measurement and the radio resource configuration that require the UE to know the SFN of the respective target SpCell (e.g. measurement gaps, periodic CQI reporting, scheduling request configuration, sounding RS configuration), if any, upon acquiring the SFN of that target SpCell;
2> for each DRB configured as DAPS bearer, request uplink data switching to the PDCP entity, as specified in TS 38.323 [5];
2> if the reconfigurationWithSync was included in spCellConfig of an MCG:
3> if T390 is running:
4> stop timer T390 for all access categories;
4> perform the actions as specified in 5.3.14.4.
3> if T350 is running:
4> stop timer T350;
3> if RRCReconfiguration does not include dedicatedSIB1-Delivery and
3> if the active downlink BWP, which is indicated by the firstActiveDownlinkBWP-Id for the target SpCell of the MCG, has a common search space configured by searchSpaceSIB1:
4> acquire the SIB1, which is scheduled as specified in TS 38.213 [13], of the target SpCell of the MCG;
4> upon acquiring SIB1, perform the actions specified in clause 5.2.2.4.2;
2> if the RRCReconfiguration message is applied due to a conditional reconfiguration execution and the RRCReconfiguration message is contained in an entry in MCG VarConditionalReconfig that includes the subsequentCondReconfig:
3> for each entry in the condReconfigList within the MCG VarConditionalReconfig:
4> if there is an entry in condExecutionCondToAddModList within the subsequentCondReconfig that has subsequentCondReconfigId matching the condReconfigId in the entry of the condReconfigList:
5> if subsequentCondExecutionCondSCG is included in the entry of the condExecutionCondToAddModList:
6> store in the condExecutionCondSCG in the entry of the condReconfigList the value of subsequentCondExecutionCondSCG in the entry of the condExecutionCondToAddModList;
2> if the RRCReconfiguration message is applied due to a conditional reconfiguration execution and the RRCReconfiguration message is contained in an entry in SCG VarConditionalReconfig that includes the subsequentCondReconfig:
3> for each entry in the condReconfigList within the SCG VarConditionalReconfig:
4> if there is an entry in condExecutionCondToAddModList within the subsequentCondReconfig that has subsequentCondReconfigId matching the condReconfigId in the entry of the condReconfigList:
5> if subsequentCondExecutionCond is included in the entry of the condExecutionCondToAddModList:
6> store in the condExecutionCond in the entry of the condReconfigList the value of subsequentCondExecutionCond in the entry of the condExecutionCondToAddModList;
2> if the reconfigurationWithSync was included in spCellConfig of an MCG; or
2> if the reconfigurationWithSync was included in spCellConfig of an SCG and the CPA, CPC, or subsequent CPAC was configured:
3> remove all the entries in the condReconfigList within the MCG and the SCG VarConditionalReconfig except for the entries in which subsequentCondReconfig is present, if any;
3> remove all the entries within VarConditionalReconfiguration as specified in TS 36.331 [10], clause 5.3.5.9.6, if any;
3> for each measId of the MCG measConfig, if configured, and for each measId of the SCG measConfig, if configured, if the associated reportConfig has a reportType set to condTriggerConfig:
4> if the reportConfigId is not associated with any measId indicated by the condExecutionCond or the condExecutionCondSCG in an entry of condReconfigList in VarConditionalReconfig in which subsequentCondReconfig is included; and
4> if the reportConfigId is not associated with any measId indicated by the LTM-ExecutionCondition in an entry of VarLTM-ExecutionConditionList:
5> remove the entry with the matching reportConfigId from the reportConfigList within the VarMeasConfig;
4> if the associated measObjectId is only associated to a reportConfig with reportType set to condTriggerConfig; and
4> if the measObjectId is not associated with any measId indicated by the condExecutionCond or the condExecutionCondSCG in an entry of condReconfigList in VarConditionalReconfig in which subsequentCondReconfig is included; and
4> if the measObjectId is not associated with any measId indicated by the LTM-ExecutionCondition in an entry of VarLTM-ExecutionConditionList:
5> remove the entry with the matching measObjectId from the measObjectList within the VarMeasConfig;
4> if the measId is not indicated by the condExecutionCond or the condExecutionCondSCG in an entry of condReconfigList in VarConditionalReconfig in which subsequentCondReconfig is included; or
4> if the measId is not indicated by the LTM-ExecutionCondition in an entry of VarLTM-ExecutionConditionList:
5> remove the entry with the matching measId from the measIdList within the VarMeasConfig;
2> if reconfigurationWithSync was included in masterCellGroup or secondaryCellGroup:
3> if the UE initiated transmission of a UEAssistanceInformation message for the corresponding cell group during the last 1 second, and the UE is still configured to provide the concerned UE assistance information for the corresponding cell group; or
3> if the RRCReconfiguration message is applied due to a conditional reconfiguration execution or an LTM cell switch procedure, and the UE is configured to provide UE assistance information for the corresponding cell group, and the UE has initiated transmission of a UEAssistanceInformation message for the corresponding cell group since it was configured to do so in accordance with 5.7.4.2:
4> initiate transmission of a UEAssistanceInformation message for the corresponding cell group in accordance with clause 5.7.4.3 to provide the concerned UE assistance information;
4> start or restart the prohibit timer (if exists) associated with the concerned UE assistance information with the timer value set to the value in corresponding configuration;
4> start or restart the leave without response timer (if exists) with the timer value set to the value in the musim-LeaveAssistanceConfig or the wait timer (if exists) with the timer value set to the value in musim-CapabilityRestrictionConfig;
3> if SIB12 is provided by the target PCell, and the UE initiated transmission of a SidelinkUEInformationNR message indicating a change of NR sidelink communication/discovery related parameters relevant in target PCell during the last 1 second preceding reception of the RRCReconfiguration message including reconfigurationWithSync in spCellConfig of an MCG; or
3> if the RRCReconfiguration message is applied due to a conditional reconfiguration execution and the UE is capable of NR sidelink communication/discovery and SIB12 is provided by the target PCell, and the UE has initiated transmission of a SidelinkUEInformationNR message since it was configured to do so in accordance with 5.8.3.2:
4> initiate transmission of the SidelinkUEInformationNR message in accordance with 5.8.3.3;
3> if any application layer measurement report container has been received from upper layers for which the successful transmission of the MeasurementReportAppLayer message or at least one segment of the message via SRB4 (if reconfigurationWithSync was included in masterCellGroup) or SRB5 (if reconfigurationWithSync was included in secondaryCellGroup) has not been confirmed by lower layers:
4> if RRC segmentation was used for the MeasurementReportAppLayer message:
5> if RRC segmentation is enabled based on the field rrc-SegAllowedSRB4 or rrc-SegAllowedSRB5 for the reportingSRB (or SRB4 if reportingSRB is not configured):
6> re-submit all segments of the MeasurementReportAppLayer message to lower layers for transmission via the reportingSRB (or SRB4 if reportingSRB is not configured);
5> else:
6> discard all segments of the MeasurementReportAppLayer message;
4> else:
5> re-submit the MeasurementReportAppLayer message to lower layers for transmission via the reportingSRB (or SRB4 if reportingSRB is not configured);
2> if reconfigurationWithSync was included in masterCellGroup and SRB4 is configured in the target cell:
3> for each application layer measurement configuration in the UE:
4> if the RRCReconfiguration message is applied due to a conditional reconfiguration execution, if transmissionOfSessionStartStop is set to true for the application layer measurement configuration and if the session status has changed since the UE was configured with the conditional reconfiguration:
5> initiate transmission of a MeasurementReportAppLayer message including appLayerSessionStatus, via SRB4 for the application layer measurement in accordance with 5.7.16.2;
2> if reconfigurationWithSync was included in masterCellGroup and the target cell provides SIB21 or provides SIB1 including nonServingCellMII:
3> if the UE initiated transmission of an MBSInterestIndication message during the last 1 second preceding reception of this RRCReconfiguration message; or
3> if the RRCReconfiguration message is applied due to a conditional reconfiguration execution, and the UE has initiated transmission of an MBSInterestIndication message after having received this RRCReconfiguration message:
4> initiate transmission of an MBSInterestIndication message in accordance with clause 5.9.4;
2> the procedure ends.
NOTE 3: The UE is only required to acquire broadcasted SIB1 if the UE can acquire it without disrupting unicast or MBS multicast data reception, i.e. the broadcast and unicast/MBS multicast beams are quasi co-located.
NOTE 4: The UE sets the content of UEAssistanceInformation according to latest configuration (i.e. the configuration after applying the RRCReconfiguration message) and latest UE preference. The UE may include more than the concerned UE assistance information within the UEAssistanceInformation according to 5.7.4.2. Therefore, the content of UEAssistanceInformation message might not be the same as the content of the previous UEAssistanceInformation message.

