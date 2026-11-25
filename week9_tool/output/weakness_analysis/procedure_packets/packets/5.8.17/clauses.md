# TS 38.331 v19.3.0 — 5.8.17 NR sidelink U2U Remote UE operation

## 5 Procedures



## 5.8 Sidelink



## 5.8.17 NR sidelink U2U Remote UE operation



## 5.8.17.1 General

This procedure is used by a UE supporting NR sidelink U2U Remote UE operation configured by upper layers to transmit NR sidelink discovery messages to evaluate AS layer conditions. The procedure is also used to perform selection and reselection of NR sidelink U2U Relay UE.

## 5.8.17.2 NR Sidelink U2U Remote UE threshold conditions

A UE capable of NR sidelink U2U Remote UE operation shall:
1> if the threshold conditions for sending Relay Discovery Solicitation message with Model B or sending Direct Communication Request message with integrated Discovery specified in this clause were previously not met:
2> if the SL-RSRP measurement of the peer NR sidelink U2U Remote UE is to be used, and if sl-RSRP-ThreshU2U is not configured, or the SL-RSRP measurement of the peer NR sidelink U2U Remote UE is below sl-RSRP-ThreshU2U by sl-HystMinU2U if configured; or
2> if the SD-RSRP measurement of the peer NR sidelink U2U Remote UE is to be used, and if sd-RSRP-ThreshU2U is not configured, or the SD-RSRP measurement of the peer NR sidelink U2U Remote UE is below sd-RSRP-ThreshU2U by sd-HystMinU2U if configured; or
2> if the peer NR sidelink U2U Remote UE is not reachable, i.e. SL-RSRP/SD-RSRP measurement of the peer sidelink U2U Remote UE is not available:
3> consider the threshold conditions to be met (entry);
1> else:
2> if the SL-RSRP measurement of the peer NR sidelink U2U Remote UE is available and is above sl-RSRP-ThreshU2U if configured; or
2> if the SD-RSRP measurement of the peer NR sidelink U2U Remote UE is available and is above sd-RSRP-ThreshU2U if configured:
3> consider the threshold conditions not to be met (leave);
1> if the threshold conditions for sending Relay Discovery Response message with Model B specified in this clause were previously not met:
2> if the sd-RSRP-ThreshU2U is not configured, or if the SD-RSRP of the NR sidelink U2U Relay UE is available and is above sd-RSRP-ThreshU2U if configured:
3> consider the threshold conditions to be met (entry);
1> else:
2> if the SD-RSRP of the NR sidelink U2U Relay UE is available and is below sd-RSRP-ThreshU2U by sd-HystMinU2U if configured:
3> consider the threshold conditions not to be met (leave);
When evaluating the peer NR sidelink U2U Remote UE, the U2U Remote UE shall apply layer 3 filtering as specified in 5.5.3.2 using the sl-FilterCoefficientU2U or sd-FilterCoefficientU2U in SL-RemoteUE-ConfigU2U if provided, before using the SL-RSRP or SD-RSRP measurement results respectively.

## 5.8.17.3 Conditions for selection and reselection of NR sidelink U2U Relay UE

A UE capable of NR sidelink U2U Remote UE operation initiates NR sidelink U2U Relay (re)selection procedure as specified in 5.8.17.4 when one of the following conditions is met:
1> if the UE does not have a selected NR sidelink U2U Relay UE:
2> if configured by upper layers to search for or select a NR sidelink U2U Relay UE; or
2> if sl-RSRP-ThreshU2U is not configured, or if the SL-RSRP measurement of the peer NR sidelink U2U Remote UE is available and is below sl-RSRP-ThreshU2U by sl-HystMinU2U if configured; or
2> if sd-RSRP-ThreshU2U is not configured, or if the SD-RSRP measurement of the peer NR sidelink U2U Remote UE is available and is below sd-RSRP-ThreshU2U by sd-HystMinU2U if configured;
1> else if the UE has a selected NR sidelink U2U Relay UE:
2> if the SL-RSRP of the currently selected NR sidelink U2U Relay UE is available and is below sl-RSRP-ThreshU2U by sl-HystMinU2U within sl-RemoteUE-ConfigU2U if configured; or
2> if the SD-RSRP of the currently selected NR sidelink U2U Relay UE is available, and is below sd-RSRP-ThreshU2U by sd-HystMinU2U within sl-RemoteUE-ConfigU2U if configured; or
NOTE: For relay selection, U2U Remote UE uses SL-RSRP measurements for relay selection trigger evaluation when there is data transmission from peer U2U Remote UE to U2U Remote UE. For relay reselection, U2U Remote UE uses SL-RSRP measurements for relay reselection trigger evaluation when there is data transmission from U2U Relay UE to U2U Remote UE. And in both cases, it is left to UE implementation whether to use SL-RSRP or SD-RSRP for relay (re)selection trigger evaluation in case of no data transmission.
2> if the upper layers indicate to (re)select another NR sidelink U2U Relay UE; or
2> if the sidelink radio link failure is detected on the PC5-RRC connection with the current NR sidelink U2U Relay UE as specified in clause 5.8.9.3.
When evaluating the currently selected NR sidelink U2U Relay UE, the U2U Remote UE shall apply layer 3 filtering as specified in 5.5.3.2 using the sl-FilterCoefficientU2U or sd-FilterCoefficientU2U in SL-RemoteUE-ConfigU2U if provided, before using the SL-RSRP or SD-RSRP measurement results respectively.

## 5.8.17.4 Actions related to selection and reselection of NR sidelink U2U Relay UE

Upon initiation of the NR sidelink U2U Relay (re)selection procedure, the UE shall:
1> perform NR sidelink discovery procedure as specified in clause 5.8.13 or U2U Relay Communication with integrated Discovery as specified in clause 5.8.8, in order to search for candidate NR sidelink U2U Relay UEs:
2> if the UE is performing NR sidelink discovery procedure as specified in clause 5.8.13:
3> when evaluating the one or more detected NR sidelink U2U Relay UEs, apply layer 3 filtering as specified in 5.5.3.2 across measurements that concern the same U2U Relay UE ID and using the sd-FilterCoefficientU2U in SIB12 (if in RRC_IDLE/INACTIVE), the sd-FilterCoefficientU2U in sl-ConfigDedicatedNR (if in RRC_CONNECTED) or the preconfigured sd-FilterCoefficientU2U as defined in 9.3 (out of coverage), before using the SD-RSRP measurement results;
3> consider a candidate NR sidelink U2U Relay UE for which SD-RSRP exceeds sd-RSRP-ThreshU2U has met the AS criteria;
2> if the UE is performing U2U Relay Communication with integrated Discovery as specified in TS 23.304 [65] and has received Direct Communication Request message(s) from one or multiple NR sidelink U2U Relay UEs:
3> when evaluating the NR sidelink U2U Relay UE(s), apply layer 3 filtering as specified in 5.5.3.2 across measurements that concern the same U2U Relay UE ID and using the sd-FilterCoefficientU2U in SIB12 (if in RRC_IDLE/INACTIVE), the sd-FilterCoefficientU2U in sl-ConfigDedicatedNR (if in RRC_CONNECTED) or the preconfigured sd-FilterCoefficientU2U as defined in 9.3 (out of coverage), before using the SL-RSRP measurement results;
3> consider a candidate NR sidelink U2U Relay UE for which SL-RSRP exceeds sd-RSRP-ThreshU2U has met the AS criteria;
1> if the UE detects any suitable NR sidelink U2U Relay UE(s):
2> consider one of the available suitable NR sidelink U2U Relay UE(s) can be selected;
1> else:
2> consider no NR sidelink U2U Relay UE to be selected.
NOTE: A candidate NR sidelink U2U Relay UE which meets all AS layer criteria defined in 5.8.17.4 and higher layer criteria defined in TS 23.304 [65] can be regarded as suitable NR sidelink U2U Relay UE by the NR sidelink U2U Remote UE. If multiple suitable NR sidelink U2U Relay UEs are available, it is up to Remote UE implementation to choose one NR sidelink U2U Relay UE. The details of the interaction with upper layers are up to UE implementation.

