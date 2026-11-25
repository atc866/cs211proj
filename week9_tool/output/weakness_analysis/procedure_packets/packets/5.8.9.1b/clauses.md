# TS 38.331 v19.3.0 — 5.8.9.1b Sidelink Carrier Configuration

## 5 Procedures



## 5.8 Sidelink



## 5.8.9 Sidelink RRC procedure



## 5.8.9.1b Sidelink Carrier Configuration



## 5.8.9.1b.1 Sidelink Carrier Release



## 5.8.9.1b.1.1 Sidelink Carrier Release Condition

For NR sidelink communication, sidelink carrier release is initiated in the following cases:
1> for unicast, if sl-CarrierId of the sidelink carrier is received in sl-CarrierToReleaseList in the RRCReconfigurationSidelink; or
1> for unicast, if a sidelink carrier failure has been indicated by MAC layer; or
1> for unicast, if the sidelink carrier release was triggered due to the configuration received within the sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR or upper layer; or
1> for unicast, if the sidelink SRB(s), DRB(s) or additional sidelink RLC bearer(s), which was associated with the sidelink carrier(s), are released according to clause 5.8.9.1a.3.1, 5.8.9.1a.1.1 or 5.8.9.1a.5.1;
5.8.9.1b.1.2 Sidelink Carrier Release Operation
The UE shall:
1> for unicast, if the sidelink carrier release was triggered due to the reception of the RRCReconfigurationSidelink message:
2> for each sl-CarrierId value included in the sl-CarrierToReleaseList:
3> if the current UE configuration includes a sidelink carrier with value sl-CarrierId:
4> release the sidelink carrier for reception.
1> for unicast, after receiving the RRCReconfigurationCompleteSidelink message, if the sidelink carrier release was triggered due to the configuration received within the sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR or indicated by upper layers:
2> for each sl-CarrierId value included in the sl-CarrierToReleaseList:
3> if the current UE configuration includes a sidelink carrier with value sl-CarrierId:
4> release the sidelink carrier for transmission;
4> indicate the sidelink carrier not as allowed carrier for the RLC bearer of the SRB to lower layer;
4> indicate the sidelink carrier not as additional allowed carrier for the RLC bearer of the DRB(s), to lower layer.

## 5.8.9.1b.2 Sidelink Carrier Addition



## 5.8.9.1b.2.1 Sidelink Carrier Addition Condition

For NR sidelink communication, sidelink carrier addition is initiated in the following cases:
1> for unicast, if sl-CarrierId of the sidelink carrier is received in sl-CarrierToAddModList in the RRCReconfigurationSidelink; or
1> for unicast, if a sidelink SRB(s), DRB(s) or additional sidelink RLC bearer(s), which is associated with the sidelink carrier(s) (taking into account at least carrier(s) mapped to the sidelink QoS flow(s) configured by the upper layer, carriers configured in sl-ConfigDedicatedNR, SIB12 or SidelinkPreconfigNR, and carrier(s) supported by both UEs), are established according to clause 5.8.9.1a.4, 5.8.9.1a.2.1 or 5.8.9.1a.6.1;
5.8.9.1b.2.2 Sidelink Carrier Addition Operation
The UE shall:
1> for unicast, if the sidelink carrier addition was triggered due to the reception of the RRCReconfigurationSidelink message:
2> for each sl-CarrierId value included in the sl-CarrierToAddModList that is not part of the current UE configuration (sidelink carrier addition):
3> add the sidelink carrier, corresponding to the sl-CarrierId, in accordance with the sl-OffsetToCarrier, subcarrierSpacing, carrierBandwidth and sl-AbsoluteFrequencyPointA for reception;
1> for unicast, after receiving the RRCReconfigurationCompleteSidelink message, if the sidelink carrier addition was triggered due to the configuration received within the sl-ConfigDedicatedNR, SIB12, SidelinkPreconfigNR or indicated by upper layers:
2> for each sl-CarrierId value included in the sl-CarrierToAddModList that is not part of the current UE configuration (sidelink carrier addition):
3> add the sidelink carrier, corresponding to the sl-CarrierId, in accordance with the sl-AbsoluteFrequencyPointA for transmission;
3> indicate the sidelink carrier as additional allowed carrier for the RLC bearer of the SRB, in addition to carrier as indicated in sl-FreqInfoList, from carrier(s) mapped to the sidelink QoS flow(s) configured by the upper layer, to lower layer;
3> indicate the sidelink carrier as additional allowed carrier for the RLC bearer of the DRB(s), for which the sidelink carrier is mapped to the sidelink QoS flow(s) configured by the upper layer, to lower layer;

