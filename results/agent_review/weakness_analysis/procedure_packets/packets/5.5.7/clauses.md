# TS 38.331 v19.3.0 — 5.5.7 Measurement related actions

## 5 Procedures



## 5.5 Measurements



## 5.5.7 Measurement related actions



## 5.5.7.1 Speed dependant scaling of measurement related parameters

The UE shall adjust the value of the following parameter configured by the NR depending on the UE speed: timeToTrigger. The UE shall apply one of the three levels, which are selected as follows:
The UE shall:
1> perform mobility state detection using the mobility state detection as specified in TS 38.304 [20] with the following modifications:
2> counting handovers instead of cell reselections;
2> applying the parameter applicable for RRC_CONNECTED as included in speedStatePars within VarMeasConfig;
1> if high mobility state is detected:
2> use the timeToTrigger value multiplied by sf-High within VarMeasConfig;
1> else if medium mobility state is detected:
2> use the timeToTrigger value multiplied by sf-Medium within VarMeasConfig;
1> else:
2> no scaling is applied;

