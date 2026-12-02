# TS 38.331 v19.3.0 — 5.9.4 MBS Interest Indication

## 5 Procedures



## 5.9 MBS Broadcast



## 5.9.4 MBS Interest Indication



## 5.9.4.1 General

Figure 5.9.4.1-1: MBS Interest Indication
The purpose of this procedure is to inform the network that the UE in RRC_CONNECTED is receiving or is interested to receive MBS broadcast service(s) and/or to inform the network about the priority of MBS broadcast versus unicast and multicast MRB reception. MBS Interest Indication can only be sent after AS security activation.

## 5.9.4.2 Initiation

An MBS capable UE in RRC_CONNECTED may initiate the procedure in several cases including upon successful connection establishment/resume, upon entering or leaving the broadcast service area, upon MBS broadcast session start or stop, upon change of interest, upon change of priority between MBS broadcast reception and unicast/multicast reception, upon change to a PCell providing SIB21 (i.e. where the SIB1 scheduling information contains SIB21), upon receiving SIB20 of an SCell via dedicated signalling, upon handover, and upon RRC connection re-establishment, upon change to a PCell providing nonServingCellMII in SIB1, upon starting or stopping reception of MBS broadcast service on a non-serving cell, upon change of CFR information or subcarrier spacing for MBS broadcast reception on a non-serving cell. If the UE does not have the CFR information and subcarrier spacing for MBS broadcast reception on a non-serving cell at the time it sends the MBS Interest Indication, the UE sends another MBS Interest Indication after it has acquired this information from the non-serving cell.
Upon initiating the procedure, the UE shall:
1> if SIB21 is provided by the PCell; or
1> if nonServingCellMII is provided in SIB1 by the PCell:
2> ensure having a valid version of SIB21 for the PCell, if present;
2> if the UE did not transmit MBS Interest Indication since last entering RRC_CONNECTED state; or
2> if SIB21 is provided and since the last time the UE transmitted an MBS Interest Indication to a PCell providing SIB21, the UE connected to a PCell, not providing SIB21; or
2> if nonServingCellMII is provided in SIB1 and since the last time the UE transmitted an MBS Interest Indication to a PCell providing nonServingCellMII in SIB1, the UE connected to a PCell not providing nonServingCellMII in SIB1:
3> if the set of MBS broadcast frequencies of interest, determined in accordance with 5.9.4.3, is not empty:
4> set the contents of MBS Interest Indication according to 5.9.4.5 and initiate transmission of the MBSInterestIndication message;
2> else:
3> if the set of MBS broadcast frequencies of interest, determined in accordance with 5.9.4.3, is different from mbs-FreqList included in the last transmission of the MBS Interest Indication; or
3> if the set of MBS broadcast frequencies of interest for MBS broadcast reception on non-serving cell, determined in accordance with 5.9.4.3, is different from freqInfoMBS included in the last transmission of the MBS Interest Indication; or
3> if any of the subcarrier spacing and the CFR information for MBS broadcast reception on non-serving cell has changed since the last transmission of the MBS Interest Indication; or
3> if the subcarrier spacing and the CFR information for MBS broadcast reception on non-serving cell have been acquired from the non-serving cell which were not reported in the previous MBS Interest Indication; or
3> if the prioritisation of reception of all indicated MBS broadcast frequencies compared to reception of any of the established unicast bearers and multicast MRBs has changed since the last transmission of the MBS Interest Indication:
4> set the contents of MBS Interest Indication according to 5.9.4.5 and initiate transmission of the MBSInterestIndication message;
NOTE: The UE may send MBS Interest Indication even when it is able to receive the MBS services it is interested in, i.e. to avoid that the network allocates a configuration inhibiting MBS broadcast reception.
3> else if SIB20 is provided for the PCell or for the SCell:
4> if since the last time the UE transmitted the MBS Interest Indication, the UE connected to a PCell not providing SIB20 and the UE was not provided with SIB20 for an SCell; or
4> if the set of MBS broadcast services of interest determined in accordance with 5.9.4.4 is different from mbs-ServiceList included in the last transmission of the MBS Interest Indication:
5> set the contents of MBS Interest Indication according to 5.9.4.5 and initiate the transmission of MBSInterestIndication message.

## 5.9.4.3 MBS frequencies of interest determination

The UE shall:
1> consider a frequency to be part of the MBS frequencies of interest if the following conditions are met:
2> at least one MBS session the UE is receiving or interested to receive via a broadcast MRB is ongoing or about to start; and
NOTE 1: The UE may determine whether the session is ongoing or about to start from the start and stop time indicated in the User Service Description (USD), see TS 38.300 [2] or TS 23.247 [67].
2> for at least one of these MBS sessions, SIB21 acquired from the PCell or a non-serving cell includes mapping between the concerned frequency and one or more MBS FSAIs indicated in the USD for this session, or for at least one of these MBS sessions, the concerned frequency is not included in SIB21 but is indicated in the USD for this session; and
NOTE 2: The UE considers a frequency to be part of the MBS frequencies of interest even though NG-RAN may (temporarily) not employ a broadcast MRB for the concerned session, i.e., the UE does not verify if the session is indicated on MCCH.
2> the supportedBandCombinationList the UE included in UE-NR-Capability contains at least one band combination including the concerned MBS frequency.
NOTE 3: When evaluating which frequencies the UE is capable of receiving, the UE does not take into account whether they are currently configured as serving frequencies.

## 5.9.4.4 MBS services of interest determination

The UE shall:
1> consider an MBS service to be part of the MBS services of interest if the following conditions are met:
2> the UE is receiving or interested to receive this service via a broadcast MRB; and
2> the session of this service is ongoing or about to start; and
2> one or more MBS FSAIs in the USD for this service is included in SIB21 acquired from the PCell for a frequency belonging to the set of MBS frequencies of interest, determined according to 5.9.4.3 or SIB21 acquired from the PCell does not provide the frequency mapping for the concerned service but that frequency is included in the USD for this service.
NOTE: The UE may determine whether the session is ongoing or about to start from the start and stop time indicated in the User Service Description (USD), see TS 38.300 [2] or TS 23.247 [67].

## 5.9.4.5 Setting of the contents of MBS Interest Indication

The UE shall set the contents of the MBS Interest Indication as follows:
1> if the UE has a valid version of SIB21 for the PCell; and
1> if the set of MBS frequencies of interest, determined in accordance with 5.9.4.3, is not empty:
2> include mbs-FreqList and set it to include the MBS frequencies of interest sorted by decreasing order of interest, using the absoluteFrequencySSB for serving frequency, if applicable, and the ARFCN-ValueNR(s) as included in SIB21 or in USD (for neighbouring frequencies);
2> include mbs-Priority if the UE prioritises reception of all indicated MBS frequencies above reception of any of the unicast bearers and multicast MRBs;
NOTE 1: If the UE prioritises MBS broadcast reception and unicast/multicast data cannot be supported because of congestion on the MBS carrier(s), NG-RAN may for example initiate release of unicast bearers/multicast MRBs.
2> if SIB20 is provided for the PCell or for the SCell:
3> include mbs-ServiceList and set it to indicate the set of MBS services of interest sorted by decreasing order of interest determined in accordance with 5.9.4.4;
NOTE 2: The mbs-ServiceList is not required to be used by the NG-RAN to determine the frequency on which to enable MBS broadcast reception for the UE.
1> if nonServingCellMII is provided in SIB1 by the PCell; and
1> if the set of MBS frequencies for MBS broadcast reception on non-serving cell, determined in accordance with 5.9.4.3, is not empty:
2> include freqInfoMBS;
2> if the UE has acquired cfr-InfoMBS and subcarrierSpacing for MBS broadcast reception on the non-serving cell:
3> include cfr-InfoMBS and subcarrierSpacing.

