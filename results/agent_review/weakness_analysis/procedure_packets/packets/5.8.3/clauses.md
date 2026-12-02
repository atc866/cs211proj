# TS 38.331 v19.3.0 — 5.8.3 Sidelink UE information for NR sidelink communication/discovery/positioning

## 5 Procedures



## 5.8 Sidelink



## 5.8.3 Sidelink UE information for NR sidelink communication/discovery/positioning



## 5.8.3.1 General

Figure 5.8.3.1-1: Sidelink UE information for NR sidelink communication/discovery/positioning
The purpose of this procedure is to inform the network that the UE:
- is interested or no longer interested to receive or transmit NR sidelink communication/discovery/positioning,
- is requesting assignment or release of transmission resource for NR sidelink communication/discovery/positioning,
- is reporting QoS parameters and QoS profile(s) related to NR sidelink communication,
- is reporting mapped frequency(ies) for each QoS flow related to NR sidelink communication,
- is reporting associated Tx Profile for each QoS flow related to NR sidelink groupcast and broadcast communication,
- is reporting that a sidelink radio link failure, sidelink RRC reconfiguration failure or a sidelink carrier failure has been detected,
- is reporting the sidelink UE capability information of the associated peer UE for unicast communication,
- is reporting the RLC mode information of the sidelink data radio bearer(s) received from the associated peer UE for unicast communication,
- is reporting the accepted sidelink DRX configuration received from the associated peer UE for NR sidelink unicast reception,
- is reporting the sidelink DRX assistance information received from the associated peer UE for NR sidelink unicast transmission, when the UE is configured with sl-ScheduledConfig,
- is reporting, for NR sidelink groupcast transmission, the sidelink DRX on/off indication for the associated Destination Layer-2 ID, when the UE is configured with sl-ScheduledConfig,
- is reporting, for NR sidelink groupcast or broadcast reception, the Destination Layer-2 ID and QoS profile(s) associated with its interested services to which sidelink DRX is applied,
- is reporting DRX configuration reject information from its associated peer UE for NR sidelink unicast transmission, when the UE is configured with sl-ScheduledConfig,
- is reporting parameters related to single hop or multi hop U2N relay operation,
- is reporting parameters related to U2U relay operation.

## 5.8.3.2 Initiation

A UE capable of NR sidelink communication or NR sidelink discovery or NR sidelink U2N relay operation including multi hop relay operation or NR sidelink U2U relay operation or NR sidelink positioning that is in RRC_CONNECTED may initiate the procedure to indicate it is (interested in) receiving or transmitting NR sidelink communication or NR sidelink discovery or NR sidelink U2N relay operation including multi hop relay operation or NR sidelink U2U relay operation or SL-PRS transmission/reception in several cases including upon successful connection establishment or resuming, upon change of interest, upon changing QoS profile(s), upon receiving UECapabilityInformationSidelink from the associated peer UE, upon RLC mode information updated from the associated peer UE or upon change to a PCell providing SIB12 including sl-ConfigCommonNR, or upon change to a PCell providing SIB23 including sl-PosConfigCommonNR. A UE capable of NR sidelink communication may initiate the procedure to request assignment of dedicated sidelink DRB configuration and transmission resources for NR sidelink communication transmission. A UE capable of NR sidelink communication may initiate the procedure to report to the network that a sidelink radio link failure, sidelink RRC reconfiguration failure or sidelink carrier failure has been declared. A UE capable of NR sidelink discovery may initiate the procedure to request assignment of dedicated resources for NR sidelink discovery transmission or NR sidelink discovery reception. A UE capable of U2N relay operation including multi hop relay operation may initiate the procedure to report/update parameters for acting as U2N Relay UE or U2N Remote UE (including L2 U2N Remote UE's source L2 ID). A UE capable of U2U relay operation may initiate the procedure to report/update parameters for acting as U2U Relay UE or U2U Remote UE. A UE capable of NR sidelink positioning may initiate the procedure to request it is interested or no longer interested in either transmitting SL-PRS or receiving SL-PRS.
A UE capable of NR sidelink operation that is in RRC_CONNECTED may initiate the procedure to report the sidelink DRX configuration received from the associated peer UE for NR sidelink unicast reception, upon accepting the sidelink DRX configuration from the associated peer UE. A UE capable of NR sidelink communication that is configured with sl-ScheduledConfig and is performing sidelink unicast transmission may initiate the procedure to report the sidelink DRX assistance information or the sidelink DRX configuration reject information received from the associated peer UE, upon receiving either of them from the associated peer UE. A UE capable of NR sidelink communication that is configured with sl-ScheduledConfig and is performing sidelink groupcast transmission may initiate the procedure to report the sidelink DRX on/off indication for the associated Destination Layer-2 ID. A UE capable of NR sidelink communication that is in RRC_CONNECTED may initiate the procedure to report the frequency(ies) and Tx Profile associated with each QoS flow for NR sidelink groupcast or broadcast transmission. A UE capable of NR sidelink communication that is in RRC_CONNECTED may initiate the procedure to report the frequency(ies) associated with each QoS flow for NR sidelink unicast transmission.
A UE capable of NR sidelink operation that is in RRC_CONNECTED may initiate the procedure to report the Destination Layer-2 ID and QoS profile(s) associated with its interested service(s) that sidelink DRX is applied, for NR sidelink groupcast or broadcast reception.
Upon initiating this procedure, the UE shall:
1> if SIB12 including sl-ConfigCommonNR is provided by the PCell:
2> ensure having a valid version of SIB12 for the PCell;
2> if configured by upper layers to receive NR sidelink communication on the frequency included in sl-FreqInfoList/sl-FreqInfoListSizeExt in SIB12 of the PCell:
3> if the UE did not transmit a SidelinkUEInformationNR message since last entering RRC_CONNECTED state; or
3> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell not providing SIB12 including sl-ConfigCommonNR; or
3> if the last transmission of the SidelinkUEInformationNR message did not include sl-RxInterestedFreqList; or if the frequency configured by upper layers to receive NR sidelink communication on has changed since the last transmission of the SidelinkUEInformationNR message:
4> initiate transmission of the SidelinkUEInformationNR message to indicate the NR sidelink communication reception frequency of interest in accordance with 5.8.3.3;
2> else:
3> if the last transmission of the SidelinkUEInformationNR message included sl-RxInterestedFreqList:
4> initiate transmission of the SidelinkUEInformationNR message to indicate it is no longer interested in NR sidelink communication reception in accordance with 5.8.3.3;
2> if configured by upper layers to transmit non-relay NR sidelink communication on the frequency included in sl-FreqInfoList/sl-FreqInfoListSizeExt in SIB12 of the PCell; or
2> if configured by upper layer to transmit NR sidelink L3 U2U relay communication on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L3-U2U-RelayDiscovery:
3> if the UE did not transmit a SidelinkUEInformationNR message since last entering RRC_CONNECTED state; or
3> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell not providing SIB12 including sl-ConfigCommonNR; or
3> if the last transmission of the SidelinkUEInformationNR message did not include sl-TxResourceReqList; or if the information carried by the sl-TxResourceReqList has changed since the last transmission of the SidelinkUEInformationNR message:
4> initiate transmission of the SidelinkUEInformationNR message to indicate the NR sidelink communication transmission resources required by the UE in accordance with 5.8.3.3;
2> else:
3> if the last transmission of the SidelinkUEInformationNR message included sl-TxResourceReqList:
4> initiate transmission of the SidelinkUEInformationNR message to indicate it no longer requires NR sidelink communication transmission resources in accordance with 5.8.3.3;
2> if configured by upper layer to receive NR sidelink non-relay discovery messages on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-NonRelayDiscovery:
3> if the UE did not transmit a SidelinkUEInformationNR message since last entering RRC_CONNECTED state; or
3> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell not providing SIB12 including sl-ConfigCommonNR or connected to a PCell providing SIB12 but not including sl-NonRelayDiscovery; or
3> if the last transmission of the SidelinkUEInformationNR message did not include sl-RxInterestedFreqListDisc; or if the frequency configured by upper layers to receive NR sidelink non-relay discovery messages on has changed since the last transmission of the SidelinkUEInformationNR message:
4> initiate transmission of the SidelinkUEInformationNR message to indicate the NR sidelink non-relay discovery reception frequency of interest in accordance with 5.8.3.3;
2> else:
3> if the last transmission of the SidelinkUEInformationNR message included sl-RxInterestedFreqListDisc:
4> initiate transmission of the SidelinkUEInformationNR message to indicate it is no longer interested in NR sidelink non-relay discovery messages reception in accordance with 5.8.3.3;
2> if configured by upper layer to receive NR sidelink single hop L2 U2N relay discovery messages on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L2U2N-Relay; or if configured by upper layer to receive NR sidelink multi hop L2 U2N relay discovery messages on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L2U2N-MH-Relay; or if configured by upper layer to receive NR sidelink L3 U2N relay discovery messages on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L3U2N-RelayDiscovery; or
2> if configured by upper layer to receive NR sidelink L2 U2U relay discovery messages on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L2-U2U-Relay; or
2> if configured by upper layer to receive NR sidelink L3 U2U relay discovery messages on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L3-U2U-RelayDiscovery:
3> if the UE did not transmit a SidelinkUEInformationNR message since last entering RRC_CONNECTED state; or
3> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell not providing SIB12 including sl-ConfigCommonNR; or connected to a PCell providing SIB12 but not including sl-L2U2N-Relay in case of single hop L2 U2N relay operation; or connected to a PCell providing SIB12 but not including sl-L2U2N-MH-Relay in case of multi hop L2 U2N relay operation or connected to a PCell providing SIB12 but not including sl-L3U2N-RelayDiscovery in case of L3 U2N relay operation; or
3> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell providing SIB12 but not including sl-L2-U2U-Relay in case of L2 U2U relay operation; or
3> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell providing SIB12 but not including sl-L3-U2U-RelayDiscovery in case of L3 U2U relay operation; or
3> if the last transmission of the SidelinkUEInformationNR message did not include sl-RxInterestedFreqListDisc; or if the frequency configured by upper layers to receive NR sidelink relay discovery messages on has changed since the last transmission of the SidelinkUEInformationNR message:
4> if the UE is capable of U2N Relay UE in case of single hop or Last U2N Relay UE, and if SIB12 includes sl-RelayUE-ConfigCommon; or
4> if the UE is capable of Intermediate U2N Relay UE, and if SIB12 includes sl-RelayUE-ConfigCommonMH; or
4> if the UE is selecting a U2N Relay UE / has a selected U2N Relay UE, and if SIB12 includes sl-RemoteUE-ConfigCommon; or
4> if the UE is capable of U2U Relay UE, and if SIB12 includes sl-RelayUE-ConfigCommonU2U; or
4> if the UE is selecting a U2U Relay UE / has a selected U2U Relay UE, and if SIB12 includes sl-RemoteUE-ConfigCommonU2U:
5> initiate transmission of the SidelinkUEInformationNR message to indicate the NR sidelink relay discovery reception frequency of interest in accordance with 5.8.3.3;
2> else:
3> if the last transmission of the SidelinkUEInformationNR message included sl-RxInterestedFreqListDisc:
4> initiate transmission of the SidelinkUEInformationNR message to indicate it is no longer interested in NR sidelink relay discovery messages reception in accordance with 5.8.3.3;
2> if configured by upper layer to transmit NR sidelink non-relay discovery messages on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-NonRelayDiscovery:
3> if the UE did not transmit a SidelinkUEInformationNR message since last entering RRC_CONNECTED state; or
3> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell not providing SIB12 including sl-ConfigCommonNR or connected to a PCell providing SIB12 but not including sl-NonRelayDiscovery; or
3> if the last transmission of the SidelinkUEInformationNR message did not include sl-TxResourceReqListDisc; or if the information carried by the sl-TxResourceReqListDisc has changed since the last transmission of the SidelinkUEInformationNR message:
4> initiate transmission of the SidelinkUEInformationNR message to indicate the NR sidelink non-relay discovery messages resources required by the UE in accordance with 5.8.3.3;
2> else:
3> if the last transmission of the SidelinkUEInformationNR message included sl-TxResourceReqListDisc:
4> initiate transmission of the SidelinkUEInformationNR message to indicate it no longer requires NR sidelink non-relay discovery messages resources in accordance with 5.8.3.3;
2> if configured by upper layer to transmit NR sidelink single hop L2 U2N relay discovery messages on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L2U2N-Relay; or if configured by upper layer to transmit NR sidelink multi hop L2 U2N relay discovery messages on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L2U2N-MH-Relay; or if configured by upper layer to transmit NR sidelink L3 U2N relay discovery messages on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L3U2N-RelayDiscovery; or
2> if configured by upper layer to transmit NR sidelink L2 U2U relay discovery messages on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L2-U2U-Relay; or
2> if configured by upper layer to transmit NR sidelink L3 U2U relay discovery messages on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L3-U2U-RelayDiscovery:
3> if the UE did not transmit a SidelinkUEInformationNR message since last entering RRC_CONNECTED state; or
3> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell not providing SIB12 including sl-ConfigCommonNR; or connected to a PCell providing SIB12 but not including sl-L2U2N-Relay in case of single hop L2 U2N relay operation; or connected to a PCell providing SIB12 but not including sl-L2U2N-MH-Relay in case of multi hop L2 U2N relay operation; or connected to a PCell providing SIB12 but not including sl-L3U2N-RelayDiscovery in case of L3 U2N relay operation; or
3> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell providing SIB12 but not including sl-L2-U2U-Relay in case of L2 U2U relay operation;
3> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell providing SIB12 but not including sl-L3-U2U-RelayDiscovery in case of L3 U2U relay operation; or
3> if the last transmission of the SidelinkUEInformationNR message did not include sl-TxResourceReqListDisc; or if the information carried by the sl-TxResourceReqListDisc has changed since the last transmission of the SidelinkUEInformationNR message:
4> if the UE is capable of U2N Relay UE in case of single hop, and if SIB12 includes sl-RelayUE-ConfigCommon, and if the U2N Relay UE threshold conditions as specified in 5.8.14.2 are met; or
4> if the UE is capable of Last U2N Relay UE, and if SIB12 includes sl-RelayUE-ConfigCommon, and if the Last U2N Relay UE threshold condition as specified in 5.8.14.2 are met when UE is performing Model A relay discovery as specified in TS 23.304 [65]; or
4> if the UE is capable of Last U2N Relay UE, and if SIB12 includes sl-RelayUE-ConfigCommon and sl-RelayUE-ConfigCommonMH, and if the Last U2N Relay UE threshold condition as specified in 5.8.14.2 and 5.8.19.2 are met when the UE is performing Model B relay discovery as specified in TS 23.304 [65] and not having the PC5 connection with the Candidate Child UE; or
4> if the UE is capable of Intermediate U2N Relay UE, and if SIB12 includes sl-RemoteUE-ConfigCommon, and if the U2N Remote UE threshold conditions as specified in 5.8.15.2 are met when the UE is performing Model A relay discovery as specified in TS 23.304 [65] and has the PC5 connection with the Parent UE; or
4> if the UE is capable of Intermediate U2N Relay UE, and if SIB12 includes sl-RemoteUE-ConfigCommon and sl-RelayUE-ConfigCommonMH, and if the U2N Remote UE threshold conditions as specified in 5.8.15.2 and Intermediate U2N Relay UE threshold conditions as specified in 5.8.19.2 are both met when the UE is performing Model B relay discovery as specified in TS 23.304 [65]; or
4> if the UE is selecting a U2N Relay UE / has a selected U2N Relay UE/ configured with measurement object associated to L2 U2N Relay UEs, and if SIB12 includes sl-RemoteUE-ConfigCommon, and if the U2N Remote UE threshold conditions as specified in 5.8.15.2 are met; or
4> if the UE is capable of U2U Relay UE, and if SIB12 includes sl-RelayUE-ConfigCommonU2U, and if the U2U Relay UE threshold conditions as specified in 5.8.16.2 are met; or
4> if the UE is selecting a U2U Relay UE / has a selected U2U Relay UE, and if SIB12 includes sl-RemoteUE-ConfigCommonU2U, and if the U2U Remote UE threshold conditions as specified in 5.8.17.2 are met:
5> initiate transmission of the SidelinkUEInformationNR message to indicate the NR sidelink relay discovery messages resources required by the UE in accordance with 5.8.3.3;
2> else:
3> if the last transmission of the SidelinkUEInformationNR message included sl-TxResourceReqListDisc:
4> initiate transmission of the SidelinkUEInformationNR message to indicate it no longer requires NR sidelink relay discovery messages resources in accordance with 5.8.3.3;
2> if configured by upper layer to transmit NR sidelink single hop L2 U2N relay communication on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L2U2N-Relay; or if configured by upper layer to transmit NR sidelink multi hop L2 U2N relay communication on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L2U2N-MH-Relay; or if configured by upper layer to transmit NR sidelink L3 U2N relay communication on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L3U2N-RelayDiscovery; or
2> if configured by upper layer to transmit NR sidelink L2 U2U relay communication on the frequency included in sl-FreqInfoList in SIB12 of the PCell including sl-L2-U2U-Relay:
3> if the UE did not transmit a SidelinkUEInformationNR message since last entering RRC_CONNECTED state; or
3> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell not providing SIB12 including sl-ConfigCommonNR; or connected to a PCell providing SIB12 but not including sl-L2U2N-Relay in case of single hop L2 U2N relay operation; or connected to a PCell providing SIB12 but not including sl-L2U2N-MH-Relay in case of multi hop L2 U2N relay operation; or connected to a PCell providing SIB12 but not including sl-L3U2N-RelayDiscovery in case of L3 U2N relay operation; or
3> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell providing SIB12 but not including sl-L2-U2U-Relay in case of L2 U2U relay operation; or
3> if the last transmission of the SidelinkUEInformationNR message did not include sl-TxResourceReqL2U2N-Relay; or if the information carried by the sl-TxResourceReqL2U2N-Relay has changed since the last transmission of the SidelinkUEInformationNR message; or if the last transmission of the SidelinkUEInformationNR message did not include sl-TxResourceReqL3U2N-Relay; or if the information carried by the sl-TxResourceReqL3U2N-Relay has changed since the last transmission of the SidelinkUEInformationNR message; or
3> if the last transmission of the SidelinkUEInformationNR message did not include sl-TxResourceReqL2-U2U; or if the information carried by the sl-TxResourceReqL2-U2U has changed since the last transmission of the SidelinkUEInformationNR message; or
3> if configured by upper layers not to transmit either NR sidelink L2 U2N relay communication or NR sidelink L3 U2N relay communication, and if the last transmission of the SidelinkUEInformationNR message includes both sl-TxResourceReqL2U2N-Relay and sl-TxResourceReqL3U2N-Relay:
4> if the UE is capable of U2N Relay UE; or
4> if the UE is selecting a U2N Relay UE / has a selected U2N Relay UE; or
4> if the UE is capable of L2 U2U Relay UE; or
4> if the UE is selecting a L2 U2U Relay UE / has a selected L2 U2U Relay UE:
5> initiate transmission of the SidelinkUEInformationNR message to indicate the NR sidelink relay communication transmission resources required by the UE in accordance with 5.8.3.3;
2> else:
3> if the last transmission of the SidelinkUEInformationNR message included sl-TxResourceReqL2U2N-Relay or sl-TxResourceReqL3U2N-Relay or sl-TxResourceReqL2-U2U:
4> initiate transmission of the SidelinkUEInformationNR message to indicate it no longer requires NR sidelink relay communication transmission resources in accordance with 5.8.3.3;
2> if configured by upper layers to perform NR sidelink reception on the frequency included in sl-FreqInfoList/sl-FreqInfoListSizeExt in SIB12 of the PCell and if sl-DRX-ConfigCommonGC-BC is included in SIB12-IEs:
3> if the UE received a sidelink DRX configuration in the RRCReconfigurationSidelink message for NR sidelink unicast reception from the associated peer UE and the UE accepted the sidelink DRX configuration:
4> if the UE did not transmit a SidelinkUEInformationNR message since last entering RRC_CONNECTED state; or
4> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell not providing SIB12 including sl-DRX-ConfigCommonGC-BC; or
4> if the last transmission of the SidelinkUEInformationNR message did not include sl-RxDRX-ReportList; or if the information carried by sl-RxDRX-ReportList has changed since the last transmission of the SidelinkUEInformationNR message:
5> initiate transmission of the SidelinkUEInformationNR message to report the sidelink DRX configuration in accordance with 5.8.3.3;
3> else:
4> if the last transmission of the SidelinkUEInformationNR message included sl-RxDRX-ReportList:
5> initiate transmission of the SidelinkUEInformationNR message to indicate the sidelink DRX configuration is no longer used in accordance with 5.8.3.3;
3> if the UE is performing NR sidelink groupcast or broadcast reception and is interested in a service that sidelink DRX is applied:
4> if the UE did not transmit a SidelinkUEInformationNR message since last entering RRC_CONNECTED state; or
4> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell not providing SIB12 including sl-DRX-ConfigCommonGC-BC; or
4> if the last transmission of the SidelinkUEInformationNR message did not include sl-RxInterestedGC-BC-DestList; or if the information carried by sl-RxInterestedGC-BC-DestList has changed since the last transmission of the SidelinkUEInformationNR message:
5> initiate transmission of the SidelinkUEInformationNR message to report the Destination Layer-2 ID and QoS profile(s) associated with the service(s) in accordance with 5.8.3.3;
3> else:
4> if the last transmission of the SidelinkUEInformationNR message included sl-RxInterestedGC-BC-DestList:
5> initiate transmission of the SidelinkUEInformationNR message to indicate it is no longer interested in the service that sidelink DRX is applied in accordance with 5.8.3.3;
2> if configured by upper layers to perform NR sidelink transmission on the frequency included in sl-FreqInfoList in SIB12 of the PCell and if sl-DRX-ConfigCommonGC-BC is included in SIB12-IEs and if the UE is configured with sl-ScheduledConfig:
3> if the UE received a sidelink DRX assistance information or a sidelink DRX configuration reject information from the associated peer UE for NR sidelink unicast transmission:
4> if the UE did not transmit a SidelinkUEInformationNR message since last entering RRC_CONNECTED state; or
4> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell not providing SIB12 including sl-DRX-ConfigCommonGC-BC; or
4> if the last transmission of the SidelinkUEInformationNR message did not include sl-DRX-InfoFromRxList, or sl-FailureList; or if the information carried by sl-DRX-InfoFromRxList, or sl-FailureList has changed since the last transmission of the SidelinkUEInformationNR message:
5> initiate transmission of the SidelinkUEInformationNR message to report the sidelink DRX assistance information or the sidelink DRX configuration reject information in accordance with 5.8.3.3;
NOTE: After including the SL-DRX reject information in sl-FailureList in the last transmission of the SidelinkUEInformationNR message, it is up to UE implementation to consider another sidelink DRX rejection of a new SL DRX configuration from the same associated peer UE as "change" of sl-FailureList.
3> if the UE is performing NR sidelink groupcast transmission:
4> if the UE did not transmit a SidelinkUEInformationNR message since last entering RRC_CONNECTED state; or
4> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell not providing SIB12 including sl-DRX-ConfigCommonGC-BC; or
4> if the last transmission of the SidelinkUEInformationNR message did not include sl-DRX-Indication; or if the information carried by sl-DRX-Indication has changed since the last transmission of the SidelinkUEInformationNR message:
5> initiate transmission of the SidelinkUEInformationNR message to report sidelink DRX on/off indication for the corresponding destination in accordance with 5.8.3.3;
1> if SIB23 including sl-PosConfigCommonNR is provided by the PCell:
2> ensure having a valid version of SIB23 for the PCell;
2> if configured to perform SL-PRS measurement on the frequency included in sl-PosFreqInfoList in SIB23 of the PCell:
3> if the UE did not transmit a SidelinkUEInformationNR message since last entering RRC_CONNECTED state; or
3> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell not providing SIB23 including sl-PosConfigCommonNR; or
3> if the last transmission of the SidelinkUEInformationNR message did not include sl-PosRxInterestedFreqList; or if the frequency configured to receive SL-PRS has changed since the last transmission of the SidelinkUEInformationNR message:
4> initiate transmission of the SidelinkUEInformationNR message to indicate the frequency of interest for SL-PRS reception in accordance with 5.8.3.3;
2> else:
3> if the last transmission of the SidelinkUEInformationNR message included sl-PosRxInterestedFreqList:
4> initiate transmission of the SidelinkUEInformationNR message to indicate it is no longer interested in SL-PRS reception in accordance with 5.8.3.3;
2> if configured to transmit SL-PRS on the frequency included in sl-PosFreqInfoList in SIB23 of the PCell:
3> if the UE did not transmit a SidelinkUEInformationNR message since last entering RRC_CONNECTED state; or
3> if since the last time the UE transmitted a SidelinkUEInformationNR message the UE connected to a PCell not providing SIB23 including sl-PosConfigCommonNR; or
3> if the last transmission of the SidelinkUEInformationNR message did not include sl-PosTxResourceReqList; or if the information carried by the sl-PosTxResourceReqList has changed since the last transmission of the SidelinkUEInformationNR message:
4> initiate transmission of the SidelinkUEInformationNR message to indicate the NR sidelink positioning transmission resources required by the UE in accordance with 5.8.3.3;
2> else:
3> if the last transmission of the SidelinkUEInformationNR message included sl-PosTxResourceReqList:
4> initiate transmission of the SidelinkUEInformationNR message to indicate it no longer requires NR sidelink positioning transmission resources in accordance with 5.8.3.3;

## 5.8.3.3 Actions related to transmission of SidelinkUEInformationNR message

The UE shall set the contents of the SidelinkUEInformationNR message as follows and shall include all concerned information, irrespective of what triggered the procedure:
1> if the UE initiates the procedure to indicate it is (no more) interested to receive NR sidelink communication/positioning; or
1> if the UE initiates the procedure to request (configuration/ release) of NR sidelink communication/positioning transmission resources or to report to the network that a sidelink radio link failure, sidelink RRC reconfiguration failure or sidelink carrier failure has been declared; or
1> if the UE initiates the procedure to report to the network the sidelink DRX configuration for NR sidelink unicast reception; or
1> if the UE initiates the procedure to report to the network the sidelink DRX assistance information or the sidelink DRX configuration reject information for NR sidelink unicast transmission; or
1> if the UE initiates the procedure to report to the network the Destination Layer-2 ID and QoS profile(s) associated with its interested service(s) that sidelink DRX is applied for NR sidelink groupcast or broadcast reception; or
1> if the UE initiates the procedure to report to the network the Destination Layer-2 ID and the sidelink DRX on/off indication for the corresponding destination for NR sidelink groupcast transmission; or
1> if the UE initiates the procedure to indicate it is (no more) interested to receive NR sidelink discovery messages; or
1> if the UE initiates the procedure to request (configuration/ release) of NR sidelink discovery messages transmission resources; or
1> if the UE initiates the procedure to request (configuration/ release) of NR sidelink U2N or U2U relay communication transmission resources or report other parameters related to U2N or U2U relay operation:
2> if SIB12 including sl-ConfigCommonNR is provided by the PCell:
3> if configured by upper layers to receive NR sidelink communication:
4> include sl-RxInterestedFreqList and set it to the frequency for NR sidelink communication reception;
3> if configured by upper layers to transmit non-relay NR sidelink communication and/or to transmit NR sidelink relay communication; or
3> if configured by upper layers to transmit NR sidelink L3 U2U relay communication and SIB12 includes sl-L3-U2U-RelayDiscovery:
4> include sl-TxResourceReqList and set its fields (if needed) as follows for each destination for which it requests network to assign NR sidelink communication resource:
5> set sl-DestinationIdentity to the destination identity configured by upper layer for NR sidelink communication transmission;
5> set sl-CastType to the cast type of the associated destination identity configured by the upper layer for the NR sidelink communication transmission;
5> set sl-RLC-ModeIndicationList to include the RLC mode(s) and optionally QoS profile(s) of the sidelink QoS flow(s) of the associated RLC mode(s), if the associated bi-directional sidelink DRB(s) have been established due to the configuration by RRCReconfigurationSidelink;
5> set sl-QoS-InfoList to include QoS profile(s) of the sidelink QoS flow(s) of the associated destination configured by the upper layer for the NR sidelink communication transmission;
5> set sl-TxInterestedFreqList to indicate the frequency of the associated destination for NR sidelink communication transmission;
5> set sl-TypeTxSyncList to the current synchronization reference type used on the associated sl-TxInterestedFreqList for NR sidelink communication transmission;
5> set sl-CapabilityInformationSidelink to include UECapabilityInformationSidelink message, if any, received from the associated peer UE;
5> if sl-FreqInfoListSizeExt is included in SIB12-IEs:
6> set sl-QoS-InfoList to include the frequency(ies), and Tx Profile, if any, mapped to the sidelink QoS flow(s) of the associated destination configured by the upper layer for the NR sidelink groupcast and broadcast communication transmission;
4> if a sidelink radio link failure or a sidelink RRC reconfiguration failure has been declared, according to clauses 5.8.9.3 and 5.8.9.1.8, respectively;
5> include sl-FailureList and set its fields as follows for each destination for which it reports the NR sidelink communication failure:
6> set sl-DestinationIdentity to the destination identity configured by upper layer for NR sidelink communication transmission;
6> if the sidelink RLF is detected as specified in clause 5.8.9.3:
7> set sl-Failure as rlf for the associated destination for the NR sidelink communication transmission;
6> else if RRCReconfigurationFailureSidelink is received:
7> set sl-Failure as configFailure for the associated destination for the NR sidelink communication transmission;
4> if a sidelink carrier failure has been indicated by MAC layer;
5> include sl-CarrierFailureList and set its fields as follows for each destination for which it reports the sidelink carrier failure:
6> set sl-DestinationIdentity to the destination identity for which the concerned sidelink carrier failure is indicated;
6> set sl-CarrierFailure to include the concerned carrier for which the sidelink carrier failure is indicated;
3> if SIB12 includes sl-NonRelayDiscovery and if configured by upper layers to receive NR sidelink non-relay discovery messages, or if SIB12 includes sl-L2U2N-Relay and if configured by upper layers to receive NR sidelink single hop L2 U2N relay discovery messages or if SIB12 includes sl-L2U2N-MH-Relay and if configured by upper layers to receive NR sidelink multi hop L2 U2N relay discovery messages, or if SIB12 includes sl-L3U2N-RelayDiscovery and if configured by upper layers to receive NR sidelink L3 U2N relay discovery messages; or
3> if SIB12 includes sl-L2-U2U-Relay and if configured by upper layers to receive NR sidelink L2 U2U relay discovery messages; or
3> if SIB12 includes sl-L3-U2U-RelayDiscovery and if configured by upper layers to receive NR sidelink L3 U2U relay discovery messages:
4> include sl-RxInterestedFreqListDisc and set it to the frequency for NR sidelink discovery messages reception;
3> if SIB12 includes sl-L2U2N-Relay or sl-L2U2N-MH-Relay and the UE is capable of L2 U2N remote UE:
4> include sl-SourceIdentityRemoteUE and set it to the source identity configured by upper layer for NR sidelink L2 U2N relay communication transmission;
3> if SIB12 includes sl-NonRelayDiscovery and if configured by upper layers to transmit NR sidelink non-relay discovery messages, or if SIB12 includes sl-L2U2N-Relay and if configured by upper layers to transmit NR sidelink single hop L2 U2N relay discovery messages, or if SIB12 includes sl-L2U2N-MH-Relay and if configured by upper layers to transmit NR sidelink multi hop L2 U2N relay discovery messages or if SIB12 includes sl-L3U2N-RelayDiscovery and if configured by upper layers to transmit NR sidelink L3 U2N relay discovery messages; or
3> if SIB12 includes sl-L2-U2U-Relay and if configured by upper layers to transmit NR sidelink L2 U2U relay discovery messages; or
3> if SIB12 includes sl-L3-U2U-RelayDiscovery and if configured by upper layers to transmit NR sidelink L3 U2U relay discovery messages:
4> include sl-TxResourceReqListDisc and set its fields (if needed) as follows for each destination for which it requests network to assign NR sidelink discovery messages resource:
5> set sl-DestinationIdentityDisc to the destination identity configured by upper layer for NR sidelink discovery messages transmission;
5> if the UE is acting as L2 U2N Relay UE:
6> set sl-SourceIdentityRelayUE to the source identity configured by upper layer for NR sidelink L2 U2N relay discovery messages transmission;
5> set sl-CastTypeDisc to the cast type of the associated destination identity for the NR sidelink discovery messages transmission;
5> set sl-TxInterestedFreqListDisc to indicate the frequency of the associated destination for NR sidelink discovery messages transmission;
5> set sl-TypeTxSyncListDisc to the current synchronization reference type used on the associated sl-TxInterestedFreqListDisc for NR sidelink discovery messages transmission;
5> set sl-DiscoveryType to the current discovery type of the associated destination identity configured by the upper layer for NR sidelink discovery messages transmission;
5> if the UE is acting as L2/L3 U2U Relay UE:
6> include ue-TypeU2U and set it to relayUE;
5> if the UE is acting as L2/L3 U2U Remote UE:
6> include ue-TypeU2U and set it to remoteUE;
3> if SIB12 includes sl-L2U2N-Relay and if configured by upper layers to transmit NR sidelink single hop L2 U2N relay communication and the UE is acting as L2 U2N Relay UE or if SIB12 includes sl-L2U2N-MH-Relay and if configured by upper layers to transmit NR sidelink multi hop L2 U2N relay communication and the UE is acting as L2 U2N Relay UE:
4> include sl-TxResourceReqL2U2N-Relay in sl-TxResourceReqListCommRelay and set its fields (if needed) as follows for each destination for which it requests network to assign NR sidelink L2 U2N relay communication resource:
5> set sl-DestinationIdentityL2U2N to the destination identity configured by upper layer for NR sidelink L2 U2N relay communication transmission;
5> set sl-TxInterestedFreqListL2U2N to indicate the frequency of the associated destination for NR sidelink L2 U2N relay communication transmission;
5> set sl-TypeTxSyncListL2U2N to the current synchronization reference type used on the associated sl-TxInterestedFreqListL2U2N for NR sidelink L2 U2N relay communication transmission;
5> set sl-LocalID-Request to request local ID for L2 U2N Remote UE transiting to RRC_CONNECTED or in RRC_CONNECTED state, if the UE identified by sl-DestinationIdentityL2U2N is a L2 U2N remote UE in need of local ID;
5> if the UE is not acting as Intermediate U2N Relay UE:
6> set sl-PagingIdentityRemoteUE to the paging UE ID of the direct child UE in case of multi hop or the Paging UE ID of L2 U2N Remote UE in case of single-hop, if it is not released as in 5.8.9.8.3;
5> if the UE is acting as Last U2N Relay UE:
6> set sl-PagingIdentityRemoteUEList to the one or more paging UE ID(s) of the indirect child UE connected to the child UE identified by sl-DestinationIdentityL2U2N, if not released as in 5.8.9.8.3;
5> set sl-CapabilityInformationSidelink to include UECapabilityInformationSidelink message, if any, received from peer UE;
4> include ue-Type and set it to relayUE;
3> if SIB12 includes sl-L2U2N-Relay and if configured by upper layers to transmit NR sidelink single hop L2 U2N relay communication and the UE has a selected L2 U2N Relay UE or if SIB12 includes sl-L2U2N-MH-Relay and if configured by upper layers to transmit NR sidelink multi hop L2 U2N relay communication and the UE has a selected L2 U2N Relay UE (except for the case that the UE is an Intermediate U2N Relay UE and has at least one connected child UE):
4> include sl-TxResourceReqL2U2N-Relay in sl-TxResourceReqListCommRelay and set its fields (if needed) as follows to request network to assign NR sidelink L2 U2N relay communication resource:
5> set sl-TxInterestedFreqListL2U2N to indicate the frequency of the associated destination for NR sidelink L2 U2N relay communication transmission;
5> set sl-TypeTxSyncListL2U2N to the current synchronization reference type used on the associated sl-TxInterestedFreqListL2U2N for NR sidelink L2 U2N relay communication transmission;
5> set sl-CapabilityInformationSidelink to include UECapabilityInformationSidelink message, if any, received from peer UE;
4> include ue-Type and set it to remoteUE;
3> if SIB12 includes sl-L3U2N-RelayDiscovery and if configured by upper layers to transmit NR sidelink L3 U2N relay communication:
4> include sl-TxResourceReqL3U2N-Relay in sl-TxResourceReqListCommRelay and set its fields (if needed) as follows for each destination for which it requests network to assign NR sidelink L3 U2N relay communication resource:
5> set sl-DestinationIdentity to the destination identity configured by upper layer for NR sidelink L3 U2N relay communication transmission;
5> set sl-CastType to the cast type of the associated destination identity configured by the upper layer for the NR sidelink L3 U2N relay communication transmission;
5> set sl-RLC-ModeIndicationList to include the RLC mode(s) and optionally QoS profile(s) of the sidelink QoS flow(s) of the associated RLC mode(s), if the associated bi-directional sidelink DRB(s) have been established due to the configuration by RRCReconfigurationSidelink;
5> set sl-QoS-InfoList to include QoS profile(s) of the sidelink QoS flow(s) of the associated destination configured by the upper layer for the NR sidelink L3 U2N relay communication transmission;
5> set sl-TxInterestedFreqList to indicate the frequency of the associated destination for NR sidelink L3 U2N relay communication transmission;
5> set sl-TypeTxSyncList to the current synchronization reference type used on the associated sl-TxInterestedFreqList for NR sidelink L3 U2N relay communication transmission;
5> set sl-CapabilityInformationSidelink to include UECapabilityInformationSidelink message, if any, received from peer UE;
4> include ue-Type and set it to relayUE if the UE is acting as NR sidelink L3 U2N Relay UE or to remoteUE otherwise;
3> if SIB12 includes sl-L2-U2U-Relay and if configured by upper layers to transmit NR sidelink L2 U2U relay communication and the UE is acting as L2 U2U Relay UE:
4> include sl-TxResourceReqL2-U2U and set its fields (if needed) as follows for each destination for which it requests network to assign NR sidelink L2 U2U relay communication resource:
5> set sl-DestinationIdentityL2-U2U to the destination identity configured by upper layer for NR sidelink L2 U2U relay communication transmission to the target L2 U2U Remote UE;
5> set sl-TxInterestedFreqListL2-U2U to indicate the frequency of the associated destination for NR sidelink L2 U2U relay communication transmission;
5> set sl-TypeTxSyncListL2-U2U to the current synchronization reference type used on the associated sl-InterestedFreqListL2-U2U for NR sidelink L2 U2U relay communication transmission;
5> set sl-CapabilityInformationSidelink to include UECapabilityInformationSidelink message, if any, received from the target L2 U2U Remote UE;
5> include sl-U2U-InfoList and set its fields (if needed) for each entry as follows, to report the related information of the connected L2 U2U Remote UEs:
6> include the source L2 U2U Remote UE's L2 ID in sl-SourceUE-Identity;
6> include sl-PerSLRB-QoS-InfoList, with each entry including the per-SLRB second-hop QoS profile and the corresponding sl-RemoteUE-SLRB-Identity which is set to the same value as the sl-E2E-SLRB-Index received in UEInformationRequestSidelink message from the L2 U2U Remote UE for the same end-to-end SLRB;
5> set sl-RLC-ModeIndicationListL2-U2U to include the RLC mode(s), if the associated bi-directional PC5 Relay RLC channel(s) has been established due to the configuration by RRCReconfigurationSidelink;
3> if SIB12 includes sl-L2-U2U-Relay and if configured by upper layers to transmit NR sidelink L2 U2U relay communication and the UE has a selected L2 U2U Relay UE:
4> include sl-TxResourceReqL2-U2U and set its fields (if needed) as follows to request network to assign NR sidelink L2 U2U relay communication resource:
5> set sl-DestinationIdentityL2-U2U to the destination identity configured by upper layer for NR sidelink L2 U2U relay communication transmission to L2 U2U Relay UE;
5> set sl-TxInterestedFreqListL2-U2U to indicate the frequency of the associated destination for NR sidelink L2 U2U relay communication transmission;
5> set sl-TypeTxSyncListL2-U2U to the current synchronization reference type used on the associated sl-InterestedFreqListL2-U2U for NR sidelink L2 U2U relay communication transmission;
5> set sl-CapabilityInformationSidelink to include UECapabilityInformationSidelink message received from L2 U2U Relay UE, if any;
5> include sl-U2U-InfoList and set its fields (if needed) for each entry as follows to report the related end-to-end and the first hop information for the end-to-end PC5 connection with each target L2 U2U Remote UE:
6> set sl-TargetUE-Identity to the destination identity configured by upper layer for NR sidelink L2 U2U relay communication transmission to the target L2 U2U Remote UE;
6> set sl-E2E-QoS-InfoList to include end-to-end QoS profile(s) of the sidelink QoS flow(s) of the associated destination configured by the upper layer for the NR sidelink L2 U2U relay communication transmission to the target L2 U2U Remote UE;
6> set sl-PerHop-QoS-InfoList to include the first-hop split PDB of the sidelink QoS flow(s) received from the sl-SplitQoS-InfoListPC5 in UEInformationResponseSidelink message for the associated destination in accordance with the received sl-TargetUE-Identity;
6> set sl-CapabilityInformationTargetRemoteUE to include the related UE capability information received from the target L2 U2U Remote UE, if any;
3> if sl-DRX-ConfigCommonGC-BC is included in SIB12-IEs:
4> if configured by upper layers to perform NR sidelink reception:
5> include sl-RxDRX-ReportList and set its fields (if needed) as follows for each destination for which it reports to network:
6> set sl-DRX-ConfigFromTx to include the accepted sidelink DRX configuration of the associated destination for NR sidelink unicast communication, if received from the associated peer UE;
5> include sl-RxInterestedGC-BC-DestList and set its fields (if needed) as follows for each Destination Layer-2 ID for which it reports to network:
6> set sl-RxInterestedQoS-InfoList to include the QoS profile of its interested service(s) that sidelink DRX is applied for the associated destination for NR sidelink groupcast or broadcast reception;
NOTE 1: It is up to UE implementation to set the QoS profile in sl-RxInterestedQoS-InfoList for reception of NR sidelink discovery message or ProSe Direct Link Establishment Request message as described in TS 24.554 [72], or for reception of Direct Link Establishment Request message as described in TS 24.587 [57].
6> set sl-DestinationIdentity to the associated destination identity configured by upper layer for NR sidelink groupcast or broadcast reception;
4> if configured by upper layers to perform NR sidelink transmission and configured with sl-ScheduledConfig:
5> include sl-TxResourceReqList and/or sl-TxResourceReqListCommRelay and/or sl-FailureList and set its fields (if needed) as follows for each destination for which it reports to network:
6> set sl-DRX-InfoFromRxList to include the sidelink DRX assistance information of the associated destination, if any, received from the associated peer UE;
6> if the RRCReconfigurationCompleteSidelink message includes the sl-DRX-ConfigReject:
7> set sl-Failure as drxReject-v1710 for the associated destination for the NR sidelink communication transmission;
6> set sl-DRX-Indication to include the sidelink DRX on/off indication for the associated destination for NR sidelink groupcast transmission;
3> if SIB12 includes sl-PRS-ResourcesSharedSL-PRS-RP:
4> if configured to perform SL-PRS measurements:
5> include sl-PosRxInterestedFreqList2 and set it to the frequency configured with sl-PRS-ResourcesSharedSL-PRS-RP for SL-PRS reception;
4> if configured to transmit SL-PRS:
5> include sl-PosTxResourceReqList and set its fields (if needed) as follows for each destination for which it requests network to assign SL-PRS resource:
6> set sl-PosDestinationIdentity to the destination identity configured by upper layer for SL-PRS transmission;
6> set sl-PosCastType to the cast type of the associated destination identity configured by the upper layer for SL-PRS transmission;
6> set sl-PosTxInterestedFreqList2 to indicate the frequency configured with sl-PRS-ResourcesSharedSL-PRS-RP of the associated destination for SL-PRS transmission;
6> set sl-PosTypeTxSyncList2 to the current synchronization reference type used on the associated sl-PosTxInterestedFreqList2 for SL-PRS transmission;
6> set sl-PosQoS-InfoList to include the SL-PRS transmission QoS profile;
5> include sl-TxResourceReqList and set its fields (if needed) as follows for each destination for which it requests network to assign SL-PRS resource:
6> set sl-PosDestinationIdentity to the destination identity configured by upper layer for NR sidelink positioning transmission;
6> set sl-CapabilityInformationSidelink to include UECapabilityInformationSidelink message, if any, received from the associated peer UE;
2> if SIB23 including sl-PosConfigCommonNR is provided by the PCell;
3> if configured to transmit SL-PRS:
4> include sl-PosTxResourceReqList and set its fields (if needed) as follows for each destination for which it requests network to assign SL-PRS resource:
5> set sl-PosDestinationIdentity to the destination identity configured by upper layer for SL-PRS transmission;
5> set sl-PosCastType to the cast type of the associated destination identity configured by the upper layer for the SL-PRS transmission;
5> set sl-PosTxInterestedFreqList to indicate the frequency of the associated destination for SL-PRS transmission;
5> set sl-PosTypeTxSyncList to the current synchronization reference type used on the associated sl-PosTxInterestedFreqList for SL-PRS transmission;
5> set sl-PosQoS-InfoList to include the SL-PRS transmission QoS profile;
5> set sl-CapabilityInformationSidelink to include UECapabilityInformationSidelink message, if any, received from the associated peer UE;
3> if configured to perform SL-PRS measurements;
4> include sl-PosRxInterestedFreqList and set it to the frequency for SL-PRS reception;
1> if the UE initiates the procedure while connected to an E-UTRA PCell:
2> submit the SidelinkUEInformationNR to lower layers via SRB1, embedded in E-UTRA RRC message ULInformationTransferIRAT as specified in TS 36.331 [10], clause 5.6.28;
1> else:
2> submit the SidelinkUEInformationNR message to lower layers for transmission.
NOTE 2: When multiple lists are reported in SidelinkUEInformationNR, a UE can report up to maxNrofSL-Dest-r16 SL destinations in sl-TxResourceReqList, sl-TxResourceReqListDisc and sl-TxResourceReqListCommRelay in total.

