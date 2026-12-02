# TS 38.331 v19.3.0 — 5.8.9.5a Actions related to end-to-end PC5-RRC connection release performed by L2 U2U Remote UE

## 5 Procedures



## 5.8 Sidelink



## 5.8.9 Sidelink RRC procedure



## 5.8.9.5a Actions related to end-to-end PC5-RRC connection release performed by L2 U2U Remote UE

The UE acting as sidelink L2 U2U Remote UE shall:
1> if the end-to-end PC5-RRC connection release is requested by upper layers as specified in TS 23.304 [65]:
2> release the end-to-end DRBs for this end-to-end PC5-RRC connection if configured, in according to clause 5.8.9.1a.1;
2> release the end-to-end SRBs for this end-to-end PC5-RRC connection, in according to clause 5.8.9.1a.3;
2> discard all the radio resources and configuration for this end-to-end PC5-RRC connection, including local ID pair in SRAP configuration;
2> consider the end-to-end PC5-RRC connection is released for this end-to-end PC5-RRC connection;
2> send RemoteUEInformationSidelink message to the L2 U2U Relay UE of the end-to-end PC5 connection(s) in accordance with 5.8.9.8.2;

