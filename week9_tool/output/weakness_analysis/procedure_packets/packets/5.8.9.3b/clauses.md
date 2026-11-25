# TS 38.331 v19.3.0 — 5.8.9.3b End-to-end PC5 connection failure/release related actions performed by L2 U2U Relay UE

## 5 Procedures



## 5.8 Sidelink



## 5.8.9 Sidelink RRC procedure



## 5.8.9.3b End-to-end PC5 connection failure/release related actions performed by L2 U2U Relay UE

The UE acting as NR sidelink L2 U2U Relay UE shall:
1> upon detection end-to-end PC5 connection failure due to per-hop PC5 link failure, in accordance with clause 5.8.9.3; or
1> upon detection end-to-end PC5 connection failure due to per-hop PC5 link release, in accordance with clause 5.8.9.5; or
1> upon reception of RemoteUEInfomationSidelink indicating end-to-end connection release or failure for a specific destination based on the received sl-DestinationIdentityRemoteUE, in accordance with clause 5.8.9.8.3:
2> discard the end-to-end NR sidelink communication related radio resources and configuration for this end-to-end PC5 connection, including end-to-end SRB/DRB related configuration, QoS related configuration, SRAP configuration;
2> if the PC5 link between L2 U2U relay UE and the peer L2 U2U remote UE is still available:
3> if the UE is in RRC_IDLE or RRC_INACTIVE or out of coverage:
4> trigger the PC5 Relay RLC channel deriviation procedure, according to clause 5.8.9.7.0;
3> if the UE is in RRC_CONNECTED:
4> initiate sidelink UE information procedure according to clause 5.8.3.2.

