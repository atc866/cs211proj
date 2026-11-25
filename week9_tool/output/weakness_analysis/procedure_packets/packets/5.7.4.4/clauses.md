# TS 38.331 v19.3.0 — 5.7.4.4 Relaxed measurement criterion for a stationary (e)RedCap UE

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

## 5.7.4.4 Relaxed measurement criterion for a stationary (e)RedCap UE

The relaxed measurement criterion for a stationary UE is met when:
- (SS-RSRPRefStationaryConnected – SS-RSRP) < SSearchDeltaP-StationaryConnected,
Where:
- SS-RSRP = current L3 RSRP measurement of the PCell based on SSB (dB).
- SS-RSRPRefStationaryConnected = reference SS-RSRP value of the PCell (dB), set as follows:
- at the end of RRC reconfiguration procedure as specified in 5.3.5.3, when rrm-MeasRelaxationReportingConfig is included in the RRCReconfiguration message; or
- after MAC successfully completes a Random Access procedure after applying a reconfigurationWithSync in spCellConfig while stationary criterion is configured; or
- upon an indication from lower layers that a RACH-less handover or an LTM cell switch is successfully completed for the CG while stationary criterion is configured, or
- if (SS-RSRP – SS-RSRPRefStationaryConnected) > 0; or
- if the relaxed measurement criterion has not been met for TSearchDeltaP-StationaryConnected:
- UE shall set the value of SS-RSRPRefStationaryConnected to the current SS-RSRP value of the serving cell.

