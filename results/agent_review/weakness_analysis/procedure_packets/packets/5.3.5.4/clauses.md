# TS 38.331 v19.3.0 — 5.3.5.4 Secondary cell group release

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

## 5.3.5.4 Secondary cell group release

The UE shall:
1> as a result of SCG release triggered by E-UTRA (i.e. (NG)EN-DC case) or NR (i.e. NR-DC case):
2> reset SCG MAC, if configured;
2> for each RLC bearer that is part of the SCG configuration:
3> perform RLC bearer release procedure as specified in 5.3.5.5.3;
2> for each BH RLC channel that is part of the SCG configuration:
3> perform BH RLC channel release procedure as specified in 5.3.5.5.10;
2> release the SCG configuration;
2> for each application layer measurement configuration that is part of the SCG configuration:
3> forward the measConfigAppLayerId and inform upper layers about the release of the application layer measurement configuration;
3> release the application layer measurement configuration including its fields in the UE variables VarAppLayerIdleConfig and VarAppLayerPLMN-ListConfig, if stored;
3> discard any application layer measurement reports which were not yet fully submitted to lower layers for transmission;
3> consider itself not to be configured to send application layer measurement reports for the measConfigAppLayerId;
2> discard any application layer measurement reports which were configured to be reported via SRB5 and which were not yet fully submitted to lower layers for transmission;
2> remove all the entries within the SCG VarConditionalReconfig, if any;
2> if SCG release was triggered by NR (i.e. NR-DC case):
3> remove all the entries in the condReconfigList within the MCG VarConditionalReconfig for which subsequentCondReconfig is not present and the RRCReconfiguration within condRRCReconfig does not include the masterCellGroup with reconfigurationWithSync, if any;
3> remove the servingSecurityCellSetId within the VarServingSecurityCellSetID, if any;
3> for each entry in the condReconfigList within the MCG VarConditionalReconfig for which subsequentCondReconfig is present:
4> remove the condExecutionCondSCG, if stored;
2> else (i.e. EN-DC case):
3> perform VarConditionalReconfiguration CPC removal as specified in TS 36.331 [10] clause 5.3.5.9.7;
2> stop timer T310 for the corresponding SpCell, if running;
2> stop timer T312 for the corresponding SpCell, if running;
2> stop timer T304 for the corresponding SpCell, if running.
NOTE: Release of cell group means only release of the lower layer configuration of the cell group but the RadioBearerConfig may not be released.

