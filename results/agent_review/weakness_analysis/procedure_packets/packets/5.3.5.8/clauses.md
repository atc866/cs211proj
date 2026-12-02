# TS 38.331 v19.3.0 — 5.3.5.8 Reconfiguration failure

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

## 5.3.5.8 Reconfiguration failure



## 5.3.5.8.1 Void



## 5.3.5.8.2 Inability to comply with RRCReconfiguration

NOTE 00: The UE behaviour specified in this clause does not apply to the following, and the UE ignores, i.e. does not take an action on and does not store, the fields that it does not support or does not comprehend:
- The fields in ServingCellConfigCommon that are defined in Rel-16 and later.
- The fields of searchSpaceMCCH and searchSpaceMTCH in PDCCH-ConfigCommon that are defined in Rel-17 and later.
The UE shall:
1> if the UE is in (NG)EN-DC:
2> if the UE is unable to comply with (part of) the configuration included in the RRCReconfiguration message received over SRB3;
3> if the RRCReconfiguration message was received as part of ConditionalReconfiguration:
4> continue using the configuration used prior to when the inability to comply with the RRCReconfiguration message was detected;
3> else:
4> continue using the configuration used prior to the reception of RRCReconfiguration message;
3> if MCG transmission is not suspended:
4> initiate the SCG failure information procedure as specified in clause 5.7.3 to report SCG reconfiguration error, upon which the connection reconfiguration procedure ends;
3> else:
4> initiate the connection re-establishment procedure as specified in TS 36.331 [10], clause 5.3.7, upon which the connection reconfiguration procedure ends;
2> else, if the UE is unable to comply with (part of) the configuration included in the RRCReconfiguration message received over SRB1;
3> if the RRCReconfiguration message was received as part of ConditionalReconfiguration:
4> continue using the configuration used prior to when the inability to comply with the RRCReconfiguration message was detected;
3> else:
4> continue using the configuration used prior to the reception of RRCReconfiguration message;
3> initiate the connection re-establishment procedure as specified in TS 36.331 [10], clause 5.3.7, upon which the connection reconfiguration procedure ends.
1> else if RRCReconfiguration is received via NR (i.e., NR standalone, NE-DC, or NR-DC):
2> if the UE is unable to comply with (part of) the configuration included in the RRCReconfiguration message received over SRB3;
NOTE 0: This case does not apply in NE-DC.
3> if the RRCReconfiguration message was received as part of ConditionalReconfiguration; or,
3> if the RRCReconfiguration message was received as part of ltm-Config:
4> continue using the configuration used prior to when the inability to comply with the RRCReconfiguration message was detected;
3> else:
4> continue using the configuration used prior to the reception of RRCReconfiguration message;
3> if MCG transmission is not suspended:
4> initiate the SCG failure information procedure as specified in clause 5.7.3 to report SCG reconfiguration error, upon which the connection reconfiguration procedure ends;
3> else:
4> initiate the connection re-establishment procedure as specified in clause 5.3.7, upon which the connection reconfiguration procedure ends;
2> else if the UE is unable to comply with (part of) the configuration included in the RRCReconfiguration message received over the SRB1 or if the upper layers indicate that the nas-Container is invalid:
NOTE 0a: The compliance also covers the SCG configuration carried within octet strings e.g. field mrdc-SecondaryCellGroupConfig. I.e. the failure behaviour defined also applies in case the UE cannot comply with the embedded SCG configuration or with the combination of (parts of) the MCG and SCG configurations.
NOTE 0b: The compliance also covers the V2X sidelink configuration carried within an octet string, e.g. field sl-ConfigDedicatedEUTRA. I.e. the failure behaviour defined also applies in case the UE cannot comply with the embedded V2X sidelink configuration.
3> if the RRCReconfiguration message was received as part of ConditionalReconfiguration; or,
3> if the RRCReconfiguration message was received as part of ltm-Config or ltm-ConfigNRDC:
4> continue using the configuration used prior to when the inability to comply with the RRCReconfiguration message was detected;
3> else:
4> continue using the configuration used prior to the reception of RRCReconfiguration message;
3> if AS security has not been activated:
4> perform the actions upon going to RRC_IDLE as specified in 5.3.11, with release cause 'other'
3> else if AS security has been activated but SRB2 and at least one DRB or multicast MRB or, for IAB and NCR, SRB2, have not been setup:
4> perform the actions upon going to RRC_IDLE as specified in 5.3.11, with release cause 'RRC connection failure';
3> else:
4> initiate the connection re-establishment procedure as specified in 5.3.7, upon which the reconfiguration procedure ends;
1> else if RRCReconfiguration is received via other RAT (Handover to NR failure):
2> if the UE is unable to comply with any part of the configuration included in the RRCReconfiguration message or if the upper layers indicate that the nas-Container is invalid:
3> perform the actions defined for this failure case as defined in the specifications applicable for the other RAT.
NOTE 1: The UE may apply above failure handling also in case the RRCReconfiguration message causes a protocol error for which the generic error handling as defined in clause 10 specifies that the UE shall ignore the message.
NOTE 2: If the UE is unable to comply with part of the configuration, it does not apply any part of the configuration, i.e. there is no partial success/failure, except for the MUSIM case (i.e. the UE is configured to provide MUSIM assistance information for temporary capability restriction and is unable to apply (part of) the configuration resulting from RRCReconfiguration message due to UE temporary capability restriction for MUSIM operation). For the MUSIM case, the UE does not apply above failure handling, and it is up to UE implementation how to apply RRCReconfiguration message. If UE does not perform RRC reconfiguration failure in this case, UE will provide MUSIM assistance information for temporary capability restriction as specified in 5.7.4 and still considers the configuration resulting from RRCReconfiguration message as the current configuration and baseline for delta configuration for future reconfigurations.
NOTE 3: It is up to UE implementation whether the compliance check for an RRCReconfiguration received as part of ConditionalReconfiguration is performed upon the reception of the message or upon CHO, CPA, CPC, and subsequent CPAC execution (when the message is required to be applied).
NOTE 4: It is up to UE implementation whether the compliance check for an RRCReconfiguration message received as part of an LTM-Config IE is performed upon the reception of the message or during an LTM cell switch procedure (when the message is required to be applied).

## 5.3.5.8.3 T304 expiry (Reconfiguration with sync Failure) or T420 expiry (Path switch failure)

The UE shall:
1> if T304 of the MCG expires; or
1> if T420 expires; or,
1> if the target L2 U2N Relay UE (i.e., the UE indicated by targetRelayUE-Identity in the received RRCReconfiguration message containing reconfigurationWithSync indicating path switch as specified in 5.3.5.5.2) changes its serving PCell before path switch:
2> release dedicated preambles provided in rach-ConfigDedicated if configured;
2> release dedicated msgA PUSCH resources provided in rach-ConfigDedicated if configured;
2> if any DAPS bearer is configured, and radio link failure is not detected in the source PCell, according to clause 5.3.10.3:
3> reset MAC for the target PCell and release the MAC configuration for the target PCell;
3> for each DAPS bearer:
4> release the RLC entity or entities as specified in TS 38.322 [4], clause 5.1.3, and the associated logical channel for the target PCell;
4> reconfigure the PDCP entity to release DAPS as specified in TS 38.323 [5];
3> for each SRB:
4> if the masterKeyUpdate was not received:
5> configure the PDCP entity for the source PCell with state variables continuation as specified in TS 38.323 [5];
4> release the PDCP entity for the target PCell;
4> release the RLC entity as specified in TS 38.322 [4], clause 5.1.3, and the associated logical channel for the target PCell;
4> trigger the PDCP entity for the source PCell to perform SDU discard as specified in TS 38.323 [5];
4> re-establish the RLC entity for the source PCell;
3> release the physical channel configuration for the target PCell;
3> discard the keys used in target PCell (the KgNB key, the KRRCenc key, the KRRCint key, the KUPint key and the KUPenc key), if any;
3> resume suspended SRBs in the source PCell;
3> for each non-DAPS bearer:
4> revert back to the UE configuration used for the DRB or multicast MRB in the source PCell, includes PDCP, RLC states variables, the security configuration and the data stored in transmission and reception buffers in PDCP and RLC entities ;
3> revert back to the UE measurement configuration used in the source PCell;
3> store the handover failure information in VarRLF-Report as described in the clause 5.3.10.5;
3> initiate the failure information procedure as specified in clause 5.7.5 to report DAPS handover failure.
2> else:
3> if attemptLTM-Switch is configured and the T304 of the MCG expiry is caused by an LTM cell switch execution triggered by an indication from lower layers or fulfilment of LTM cell switch execution conditions, as described in 5.3.5.18.6:
4> revert back to the UE configuration used in the source PCell except for the PDCP state variables for SRB(s) associated to the MCG;
3> else:
4> revert back to the UE configuration used in the source PCell;
3> if the associated T304 was not initiated upon cell selection performed while timer T311 was running, as defined in clause 5.3.7.3:
4> store the handover failure information in VarRLF-Report as described in the clause 5.3.10.5;
3> initiate the connection re-establishment procedure as specified in clause 5.3.7.
NOTE 1: In the context above, "the UE configuration" includes state variables and parameters of each radio bearer.
1> else if T304 of a secondary cell group expires:
2> if MCG transmission is not suspended:
3> release dedicated preambles provided in rach-ConfigDedicated, if configured;
3> release dedicated msgA PUSCH resources provided in rach-ConfigDedicated, if configured;
3> initiate the SCG failure information procedure as specified in clause 5.7.3 to report SCG reconfiguration with sync failure, upon which the RRC reconfiguration procedure ends;
2> else:
3> if the UE is in NR-DC:
4> initiate the connection re-establishment procedure as specified in clause 5.3.7;
3> else (the UE is in (NG) EN-DC):
4> initiate the connection re-establishment procedure as specified in TS 36.331 [10], clause 5.3.7;
1> else if T304 expires when RRCReconfiguration is received via other RAT (HO to NR failure):
2> reset MAC;
2> perform the actions defined for this failure case as defined in the specifications applicable for the other RAT.
NOTE 2: In this clause, the term 'handover failure' has been used to refer to 'reconfiguration with sync failure'.

