# TS 38.331 v19.3.0 — 5.8.15 NR sidelink U2N Remote UE operation

## 5 Procedures



## 5.8 Sidelink



## 5.8.15 NR sidelink U2N Remote UE operation



## 5.8.15.1 General

This procedure is used by a UE supporting NR sidelink U2N Remote UE operation configured by upper layers to transmit NR sidelink discovery message to evaluate AS layer conditions. The procedure is also used to perform selection and reselection of NR sidelink U2N Relay UE.

## 5.8.15.2 NR Sidelink U2N Remote UE threshold conditions

A UE capable of NR sidelink U2N Remote UE operation shall:
1> if the threshold conditions specified in this clause were previously not met:
2> if threshHighRemote is not configured; or the RSRP measurement of the PCell, or the cell on which the UE camps, is below threshHighRemote by hystMaxRemote if configured, or
2> if the UE has no serving cell:
3> consider the threshold conditions to be met (entry);
1> else:
2> if the RSRP measurement of the PCell, or the cell on which the UE camps, is above threshHighRemote if configured:
3> consider the threshold conditions not to be met (leave);
The L2 U2N Remote UE not configured with MP considers the cell indicated by sl-ServingCellInfo in the SL-AccessInfo-L2U2N-r17 received from the connected L2 U2N Relay UE as the PCell/camping cell.
NOTE: First U2N Relay UE and Intermediate U2N Relay UE first connects to the network via the parent U2N Relay UE(s) acting as a U2N Remote UE after checking the Remote UE threshold conditions above.

## 5.8.15.3 Selection and reselection of NR sidelink U2N Relay UE

A UE capable of NR sidelink U2N Remote UE operation that is configured by upper layers to search for a NR sidelink U2N Relay UE shall:
1> if the UE has no serving cell; or
1> if the RSRP measurement of the cell on which the UE camps (for L2 and L3 U2N Remote UE in RRC_IDLE or RRC_INACTIVE)/ the PCell (for L3 U2N Remote UE in RRC_CONNECTED) is below threshHighRemote within sl-RemoteUE-ConfigCommon/sl-RemoteUE-Config:
2> if the UE does not have a selected NR sidelink U2N Relay UE; or
2> if the UE has a selected NR sidelink U2N Relay UE, and SL-RSRP of the currently selected NR sidelink U2N Relay UE is available and is below sl-RSRP-Thresh; or
2> if the UE has a selected NR sidelink U2N Relay UE, and SL-RSRP of the currently selected NR sidelink U2N Relay UE is not available, and SD-RSRP of the currently selected U2N Relay UE is below sl-RSRP-Thresh; or
NOTE 1: U2N Remote UE uses SL-RSRP measurements for relay reselection trigger evaluation when there is data transmission from U2N Relay UE to U2N Remote UE, and it is left to UE implementation whether to use SL-RSRP or SD-RSRP for relay reselection trigger evaluation in case of no data transmission from U2N Relay UE to U2N Remote UE. If SD-RSRP is used, the discovery procedure will be performed between the U2N Remote UE and the selected U2N Relay UE.
2> if the UE has a selected NR sidelink U2N Relay UE, and upper layers indicate not to use the currently selected NR sidelink U2N Relay UE; or
2> if the UE has a selected NR sidelink U2N Relay UE, and upper layers request the release of the PC5-RRC connection; or
2> if the UE has a selected NR sidelink U2N Relay UE, and sidelink radio link failure is detected on the PC5-RRC connection with the current U2N Relay UE as specified in clause 5.8.9.3:
3> perform NR sidelink discovery procedure as specified in clause 5.8.13 in order to search for candidate NR sidelink U2N Relay UEs:
4> when evaluating the one or more detected NR sidelink U2N Relay UEs, apply layer 3 filtering as specified in 5.5.3.2 across measurements that concern the same U2N Relay UE ID and using the sl-FilterCoefficientRSRP in SIB12 (if in RRC_IDLE/INACTIVE), the sl-FilterCoefficientRSRP in sl-ConfigDedicatedNR (if in RRC_CONNECTED) or the sl-FilterCoefficientRSRP in SidelinkPreconfigNR (out of coverage), before using the SD-RSRP measurement results;
4> consider a candidate NR sidelink U2N Relay UE for which SD-RSRP exceeds sl-RSRP-Thresh by sl-HystMin has met the AS criteria;
3> if the UE detects any suitable NR sidelink U2N Relay UE(s):
4> consider one of the available suitable NR sidelink U2N relay UE(s) can be selected;
NOTE 2: A candidate NR sidelink U2N Relay UE which meets all AS layer criteria defined in 5.8.15.3 and higher layer criteria defined in TS 23.304 [65] can be regarded as suitable NR sidelink U2N Relay UE by the NR sidelink U2N Remote UE. If multiple suitable NR sidelink U2N Relay UEs are available, it is up to Remote UE implementation to choose one NR sidelink U2N Relay UE. The details of the interaction with upper layers are up to UE implementation.
NOTE 3: For L2 U2N Remote UEs in RRC_IDLE/INACTIVE and L3 U2N Remote UEs, the cell (re)selection procedure and relay (re)selection procedure run independently. If both suitable cells and suitable NR sidelink U2N Relay UEs are available, it is up to NR sidelink U2N Remote UE implementation to select either a cell or a NR sidelink U2N Relay UE. Furthermore, L3 U2N Remote UE's selection on both cell and NR sidelink U2N Relay UE is also based on UE implementation.
NOTE 4: In case of multi-hop L2 U2N Relay communication, the L2 U2N Remote UE may prioritize the selection or reselection of suitable NR sidelink U2N Relay UE based on any information available in the discovery message including the RRC state information relayUE-RRC-State. The RRC state information in the discovery message RRC container reflects the state of the UE that sends the discovery message.
3> else:
4> consider no NR sidelink U2N Relay UE to be selected.
When evaluating the currently selected NR sidelink U2N Relay UE, the U2N Remote UE should apply layer 3 filtering as specified in 5.5.3.2 using the sl-FilterCoefficientRSRP in SIB12 (if in RRC_IDLE/INACTIVE), the sl-FilterCoefficientRSRP in sl-ConfigDedicatedNR (if in RRC_CONNECTED) or the sl-FilterCoefficientRSRP in SidelinkPreconfigNR (out of coverage), before using the SL-RSRP or SD-RSRP measurement results.

