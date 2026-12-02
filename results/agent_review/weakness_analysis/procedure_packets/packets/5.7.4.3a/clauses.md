# TS 38.331 v19.3.0 — 5.7.4.3a Setting the contents of OverheatingAssistance IE

## 5 Procedures



## 5.7 Other



## 5.7.4 UE Assistance Information



## 5.7.4.1 General

Figure 5.7.4.1-1: UE Assistance Information
The purpose of this procedure is for the UE to inform the network of:
- its delay budget report carrying desired increment/decrement in the connected mode DRX cycle length; or
- its overheating assistance information; or
- its IDC assistance information; or
- its preference on DRX parameters for power saving, and its preference on cell DTX/DRX related parameters; or
- its preference on the maximum aggregated bandwidth for power saving; or
- its preference on the maximum number of secondary component carriers for power saving; or
- its preference on the maximum number of MIMO layers for power saving; or
- its preference on the minimum scheduling offset for cross-slot scheduling for power saving; or
- its preference on the RRC state; or
- configured grant assistance information for NR sidelink communication; or
- its preference in being provisioned with reference time information; or
- its preference for FR2 UL gap; or
- its preference to transition out of RRC_CONNECTED state for MUSIM operation; or
- its preference on the MUSIM gaps; or
- its preference on the MUSIM gap priority; or
- its preference on keeping the colliding MUSIM gaps; or
- its preference on the MUSIM temporary capability restriction; or
- its relaxation state for RLM measurements; or
- its relaxation state for BFD measurements; or
- availability of data and/or signalling mapped to radio bearers which are not configured for SDT; or
- its preference for the SCG to be deactivated; or
- availability of uplink data to transmit for a DRB for which there is no MCG RLC bearer while the SCG is deactivated; or
- change of its fulfilment status for RRM measurement relaxation criterion; or
- service link (specified in TS 38.300 [2]) propagation delay difference between serving cell and neighbour cell(s); or
- its preference on multi-Rx operation for FR2; or
- availability of flight path information for Aerial UE operation; or
- UL traffic information; or
- the information of the relay UE(s) with which it connects via a non-3GPP connection for MP; or
- configured grant assistance information for NR sidelink positioning; or
- its preference for gap occasion cancellation (specified in clause 10.6 in TS 38.213 [13]) ratio; or
- its preference on time offset for LP-WUS monitoring; or
- applicability of configurations subject to the applicability determination procedure; or
- its preference to be configured with or stop being configured with radio resources to perform UE-side data collection; or
- its assistance information related to logging of measurements for network-side data collection; or
- closest reference location information for assisted SMTC and measurement gap configuration in RRC_CONNECTED state; or
- its preference on L3 fast beam sweeping operation.

## 5.7.4.3a Setting the contents of OverheatingAssistance IE

The UE shall set the contents of OverheatingAssistance IE if initiated to provide overheating assistance indication for SCG in (NG)EN-DC according to clause 5.6.10.3 as specified in TS 36.331 [10]:
1> if the UE prefers to temporarily reduce the number of maximum secondary component carriers for SCG:
2> include reducedMaxCCs in the OverheatingAssistance IE;
2> set reducedCCsDL to the number of maximum PSCell and SCells of the SCG the UE prefers to be temporarily configured in downlink;
2> set reducedCCsUL to the number of maximum PSCell and SCells of the SCG the UE prefers to be temporarily configured in uplink;
1> if the UE prefers to temporarily reduce maximum aggregated bandwidth of FR1 for SCG:
2> include reducedMaxBW-FR1 in the OverheatingAssistance IE;
2> set reducedBW-FR1-DL to the maximum aggregated bandwidth the UE prefers to be temporarily configured across all downlink carriers of FR1 of the SCG;
2> set reducedBW-FR1-UL to the maximum aggregated bandwidth the UE prefers to be temporarily configured across all uplink carriers of FR1 of the SCG;
1> if the UE prefers to temporarily reduce maximum aggregated bandwidth of FR2-1 for SCG:
2> include reducedMaxBW-FR2 in the OverheatingAssistance IE;
2> set reducedBW-FR2-DL to the maximum aggregated bandwidth the UE prefers to be temporarily configured across all downlink carriers of FR2-1 of the SCG;
2> set reducedBW-FR2-UL to the maximum aggregated bandwidth the UE prefers to be temporarily configured across all uplink carriers of FR2-1 of the SCG;
1> if the UE prefers to temporarily reduce maximum aggregated bandwidth of FR2-2 for SCG:
2> include reducedMaxBW-FR2-2 in the OverheatingAssistance IE;
2> set reducedBW-FR2-2-DL to the maximum aggregated bandwidth the UE prefers to be temporarily configured across all downlink carriers of FR2-2 of the SCG;
2> set reducedBW-FR2-2-UL to the maximum aggregated bandwidth the UE prefers to be temporarily configured across all uplink carriers of FR2-2 of the SCG;
1> if the UE prefers to temporarily reduce the number of maximum MIMO layers of each serving cell operating on FR1 for SCG:
2> include reducedMaxMIMO-LayersFR1 in the OverheatingAssistance IE;
2> set reducedMIMO-LayersFR1-DL to the number of maximum MIMO layers of each serving cell operating on FR1 of the SCG the UE prefers to be temporarily configured in downlink;
2> set reducedMIMO-LayersFR1-UL to the number of maximum MIMO layers of each serving cell operating on FR1 of the SCG the UE prefers to be temporarily configured in uplink;
1> if the UE prefers to temporarily reduce the number of maximum MIMO layers of each serving cell operating on FR2-1 for SCG:
2> include reducedMaxMIMO-LayersFR2 in the OverheatingAssistance IE;
2> set reducedMIMO-LayersFR2-DL to the number of maximum MIMO layers of each serving cell operating on FR2-1 of the SCG the UE prefers to be temporarily configured in downlink;
2> set reducedMIMO-LayersFR2-UL to the number of maximum MIMO layers of each serving cell operating on FR2-1 of the SCG the UE prefers to be temporarily configured in uplink;
1> if the UE prefers to temporarily reduce the number of maximum MIMO layers of each serving cell operating on FR2-2 for SCG:
2> include reducedMaxMIMO-LayersFR2-2 in the OverheatingAssistance IE;
2> set reducedMIMO-LayersFR2-2-DL to the number of maximum MIMO layers of each serving cell operating on FR2-2 of the SCG the UE prefers to be temporarily configured in downlink;
2> set reducedMIMO-LayersFR2-2-UL to the number of maximum MIMO layers of each serving cell operating on FR2-2 of the SCG the UE prefers to be temporarily configured in uplink;

