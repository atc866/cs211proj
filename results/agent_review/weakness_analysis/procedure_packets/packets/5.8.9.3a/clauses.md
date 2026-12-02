# TS 38.331 v19.3.0 — 5.8.9.3a End-to-end PC5 connection failure related actions performed by L2 U2U Remote UE

## 5 Procedures



## 5.8 Sidelink



## 5.8.9 Sidelink RRC procedure



## 5.8.9.3a End-to-end PC5 connection failure related actions performed by L2 U2U Remote UE

The UE acting as NR sidelink L2 U2U Remote UE shall:
1> upon detection of end-to-end PC5 connection failure due to per-hop PC5 link failure, in accordance with clause 5.8.9.3; or
1> upon detection of end-to-end PC5 connection failure due to per-hop PC5 link release, in accordance with clause 5.8.9.5; or
1> upon T400 expiry for an end-to-end PC5 connection; or
1> upon integrity check failure indication from sidelink PDCP entity concerning SL-SRB2 or SL-SRB3 for an end-to-end PC5 connection; or
1> upon detection end-to-end PC5 connection failure due to reception of NotificationMessageSidelink indicating PC5 RLF from the L2 U2U Relay UE for a specific destination based on the received sl-DestinationIdentityRemoteUE, in accordance with clause 5.8.9.10.4:
2> release the end-to-end DRBs for this end-to-end PC5 connection, according to clause 5.8.9.1a.1;
2> release the end-to-end SRBs for this end-to-end PC5 connection, according to clause 5.8.9.1a.3;
2> discard the end-to-end NR sidelink communication related radio resources and configuration for this end-to-end PC5 connection, including local ID pair in SRAP configuration;
2> consider the end-to-end PC5-RRC connection is released for this end-to-end PC5 connection;
2> indicate the release of the end-to-end PC5-RRC connection to the upper layers;
2> if the end-to-end PC5 connection failure is due to T400 expiry or integrity check failure of SL-SRB2 or SL-SRB3:
3> send RemoteUEInformationSidelink message to the L2 U2U Relay UE of the end-to-end PC5 connection(s) in accordance with 5.8.9.8.2;
1> if the PC5 link between the UE and L2 U2U relay UE is not needed for U2U relay operation, but not released:
2> if the UE is in RRC_IDLE or RRC_INACTIVE or out of coverage:
3> trigger the PC5 Relay RLC channel derivation procedure, according to clause 5.8.9.7.0.

