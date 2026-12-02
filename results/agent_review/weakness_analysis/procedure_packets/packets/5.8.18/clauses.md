# TS 38.331 v19.3.0 — 5.8.18 NR sidelink positioning

## 5 Procedures



## 5.8 Sidelink



## 5.8.18 NR sidelink positioning



## 5.8.18.1 General

The purpose of this procedure is to perform NR sidelink positioning as specified in TS 38.305 [73].

## 5.8.18.2 NR sidelink positioning measurement

A UE capable of NR sidelink positioning that is configured by upper layers for performing SL-PRS measurement:
1> if the conditions for NR sidelink positioning operation as defined in 5.8.2 are met:
2> if the frequency used for NR sidelink positioning is included in sl-FreqInfoToAddModList/sl-FreqInfoToAddModListExt in RRCReconfiguration message or sl-FreqInfoList/sl-FreqInfoListSizeExt included in SIB12 and/or sl-PosFreqInfoList included in SIB23:
3> if the UE is configured with sl-RxPool and/or sl-PRS-RxPool included in RRCReconfiguration message with reconfigurationWithSync (i.e. handover):
4> configure lower layers to monitor sidelink control information and the corresponding SL-PRS using the pool(s) of resources indicated by sl-RxPool and/or sl-PRS-RxPool;
3> else if the cell chosen for NR sidelink positioning provides SIB12 and/or SIB23:
4> configure lower layers to monitor sidelink control information and the corresponding SL-PRS using the pool(s) of resources indicated by sl-RxPool in SIB12 and/or sl-PRS-RxPool in SIB23;
2> else:
3> configure lower layers to monitor sidelink control information and the corresponding SL-PRS using the pool(s) of resources that were preconfigured by sl-RxPool and/or sl-PRS-RxPool in SL-PreconfigurationNR, as defined in clause 9.3.

## 5.8.18.3 NR sidelink positioning transmission

A UE capable of NR sidelink positioning that is configured by upper layers to transmit SL-PRS shall:
1> if the conditions for NR sidelink positioning operation as defined in 5.8.2 are met:
2> if the frequency used for NR sidelink positioning is included in sl-FreqInfoToAddModList/sl-FreqInfoToAddModListExt in sl-ConfigDedicatedNR within RRCReconfiguration message or included in sl-PosConfigCommonNR within SIB23 or included in sl-ConfigCommonNR or sl-FreqInfoListSizeExt within SIB12:
3> if the UE is in RRC_CONNECTED and uses the frequency included in sl-ConfigDedicatedNR within RRCReconfiguration message:
4> if the UE is configured with sl-ScheduledConfig:
5> if T310 for MCG or T311 is running; and if sl-PRS-TxPoolExceptional or sl-TxPoolExceptional is included in sl-PosFreqInfoList or sl-FreqInfoList/sl-FreqInfoListSizeExt for the concerned frequency in SIB23 or SIB12 or included in sl-ConfigDedicatedNR in RRCReconfiguration; or
5> if T301 is running and the cell on which the UE initiated RRC connection re-establishment provides SIB23 or SIB12 including sl-PRS-TxPoolExceptional or sl-TxPoolExceptional for the concerned frequency; or
5> if T304 for MCG is running and the UE is configured with sl-PRS-TxPoolExceptional or sl-TxPoolExceptional included in sl-ConfigDedicatedNR for the concerned frequency in RRCReconfiguration:
6> configure lower layers to perform the sidelink resource allocation scheme 2 based on random selection using the resource pool indicated by sl-PRS-TxPoolExceptional or sl-TxPoolExceptional as defined in TS 38.321 [3];
5> else:
6> configure lower layers to perform the sidelink resource allocation scheme 1 for NR sidelink positioning;
5> if T311 is running, configure the lower layers to release the resources indicated by rrc-ConfiguredSidelinkGrant (if any);
4> if the UE is configured with sl-UE-SelectedConfig:
5> if a result of full sensing, if selected and is allowed by sl-PosAllowedResourceSelectionConfig, on the resources configured in sl-PRS-TxPoolSelectedNormal or by sl-AllowedResourceSelectionConfig, on the resources configured in sl-TxPoolSelectedNormal for the concerned frequency included in sl-ConfigDedicatedNR within RRCReconfiguration is not available in accordance with TS 38.214 [19];
6> if sl-TxPoolExceptional or sl-PRS-TxPoolExceptional for the concerned frequency is included in RRCReconfiguration; or
6> if the PCell provides SIB12 and/or SIB23 including sl-TxPoolExceptional or sl-PRS-TxPoolExceptional in sl-FreqInfoList/sl-FreqInfoListSizeExt or sl-PosFreqInfoList for the concerned frequency:
7> configure lower layers to perform the sidelink resource allocation scheme 2 based on random selection using the pool of resources indicated by sl-TxPoolExceptional or sl-PRS-TxPoolExceptional as defined in TS 38.321 [3];
5> else, if the sl-PRS-TxPoolSelectedNormal or sl-TxPoolSelectedNormal for the concerned frequency is included in the sl-ConfigDedicatedNR within RRCReconfiguration:
6> configure lower layers to perform the sidelink resource allocation scheme 2 based on resource selection operation according to sl-PosAllowedResourceSelectionConfig (as defined in TS 38.321 [3] and TS 38.214 [19]) using the pools of resources indicated by sl-PRS-TxPoolSelectedNormal for the concerned frequency, or based on resource selection operation according to sl-AllowedResourceSelectionConfig (as defined in TS 38.321 [3] and TS 38.214 [19]) using the pools of resources indicated by sl-TxPoolSelectedNormal for the concerned frequency;
3> else:
4> if the cell chosen for NR sidelink positioning transmission provides SIB23 or SIB12:
5> if SIB23 includes sl-PRS-TxPoolSelectedNormal for the concerned frequency, and a result of full sensing, if selected and is allowed by sl-PosAllowedResourceSelectionConfig, on the resources configured in the sl-PRS-TxPoolSelectedNormal is available in accordance with TS 38.214 [19] or random selection, if allowed by sl-PosAllowedResourceSelectionConfig, is selected:
6> configure lower layers to perform the sidelink resource allocation scheme 2 based on resource selection operation according to sl-PosAllowedResourceSelectionConfig using the pools of resources indicated by sl-PosTxPoolSelectedNormal for the concerned frequency as defined in TS 38.321 [3];
5> if SIB12 includes sl-TxPoolSelectedNormal for the concerned frequency, and a result of full sensing, if selected and is allowed by sl-AllowedResourceSelectionConfig, on the resources configured in the sl-TxPoolSelectedNormal is available in accordance with TS 38.214 [19] or random selection, if allowed by sl-AllowedResourceSelectionConfig, is selected:
6> configure lower layers to perform the sidelink resource allocation scheme 2 based on resource selection operation according to sl-AllowedResourceSelectionConfig using the pools of resources indicated by sl-TxPoolSelectedNormal for the concerned frequency as defined in TS 38.321 [3];
5> else if SIB23 includes sl-PRS-TxPoolExceptional or SIB12 includes sl-TxPoolExceptional for the concerned frequency:
6> from the moment the UE initiates RRC connection establishment or RRC connection resume, until receiving an RRCReconfiguration including sl-ConfigDedicatedNR, or receiving an RRCRelease or an RRCReject; or
6> if a result of full sensing, if selected and is allowed by sl-PosAllowedResourceSelectionConfig, on the resources configured in sl-PRS-TxPoolSelectedNormal or if selected and is allowed by sl-AllowedResourceSelectionConfig, on the resources configured in sl-TxPoolSelectedNormal for the concerned frequency in SIB12 and/or SIB23 is not available in accordance with TS 38.214 [19]:
7> configure lower layers to perform the sidelink resource allocation scheme 2 based on random selection (as defined in TS 38.321 [3]) using the pool of resources indicated by sl-PRS-TxPoolExceptional or sl-TxPoolExceptional for the concerned frequency;
2> else:
3> configure lower layers to perform the sidelink resource allocation scheme 2 based on resource selection operation according to sl-PosAllowedResourceSelectionConfig or sl-AllowedResourceSelectionConfig (as defined in TS 38.321 [3] and TS 38.214 [19]) using the pools of resources indicated by sl-PRS-TxPoolSelectedNormal or sl-TxPoolSelectedNormal in SL-PreconfigurationNR for the concerned frequency.
NOTE: Void.
NOTE 1: The UE continues to use resources configured in rrc-ConfiguredSidelinkGrant (while T310 is running) until it is released (i.e. until T310 has expired). The UE does not use sidelink configured grant type 2 resources while T310 is running.
NOTE 2: In case of RRC reconfiguration with sync, the UE uses resources configured in rrc-ConfiguredSidelinkGrant (while T304 on the MCG is running) if provided by the target cell.
NOTE 3: It is up to UE implementation to determine, in accordance with TS 38.321[3], which resource pool to use if multiple resource pools are configured, and which resource allocation scheme is used in the AS based on UE capability (for a UE in RRC_IDLE/RRC_INACTIVE) and the allowed resource schemes sl-PosAllowedResourceSelectionConfig or sl-AllowedResourceSelectionConfig in the resource pool configuration.

