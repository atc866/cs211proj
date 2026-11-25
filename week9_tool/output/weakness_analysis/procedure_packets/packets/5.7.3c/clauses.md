# TS 38.331 v19.3.0 — 5.7.3c Indirect path failure information

## 5 Procedures



## 5.7 Other



## 5.7.3c Indirect path failure information



## 5.7.3c.1 General

Figure 5.7.3c.1-1: Indirect path failure information
The purpose of this procedure is to inform the network about an indirect path failure the MP remote UE has experienced.

## 5.7.3c.2 Initiation

In case of MP, a MP remote UE initiates the procedure to report indirect path failures when neither MCG transmission nor indirect path transmission is suspended and when one of the following conditions is met:
1> upon detecting a SL indirect path failure resulting from sidelink radio link failure on the PC5 unicast link or reception of NotificationMessageSidelink from the L2 U2N Relay UE (except indicating relayUE-HO), or SL indirect path addition/change failure in accordance with 5.3.5.17.2.3, or PC5-RRC connection release requested by upper layers in accordance with clause 5.8.9.5; or
1> upon detecting a N3C indirect path failure, including N3C connection failure or Uu failure of the N3C relay UE with N3C indirect path, or N3C indirect path addition/change failure in accordance with 5.3.5.17.3.2a;
Upon initiating the procedure, the UE shall:
1> if the procedure was initiated to report SL indirect path failure:
2> reset the sidelink specific MAC of the L2 U2N relay UE;
2> stop T421 if running;
1> suspend indirect path transmission for all SRBs and DRBs;
1> initiate transmission of the IndirectPathFailureInformation message in accordance with 5.7.3c.4;

## 5.7.3c.3 Failure type determination

The L2 U2N Remote UE configured with SL indirect path shall set the indirect path failure type as follows:
1> if the UE initiates transmission of the IndirectPathFailureInformation message due to T421 expiry in accordance with clause 5.3.5.16.1.3:
2> set the failureTypeIndirectPath as t421-Expiry;
1> else if the UE initiates transmission of the IndirectPathFailureInformation message due to reception of the NotificationMessageSidelink including indicationType, in accordance with clause 5.8.9.10.4:
2> set the failureTypeIndirectPath as the value in indicationType received from NotificationMessageSidelink (except relayUE-CellReselection);
1> else if the UE initiates transmission of the IndirectPathFailureInformation message due to sidelink radio link failure in accordance with clause 5.8.9.3:
2> set the failureTypeIndirectPath as sl-Failure;
1> else if the UE initiates transmission of the IndirectPathFailureInformation message due to PC5-RRC connection release requested by upper layers in accordance with clause 5.8.9.5:
2> set the failureTypeIndirectPath as sl-PC5-Release;
1> else if the UE initiates transmission of the IndirectPathFailureInformation message due to that the (target) L2 U2N Relay UE (i.e., the UE indicated by sl-IndirectPathRelayUE-Identity in the received sl-IndirectPathAddChange) changes its serving cell to a different cell from the target cell (i.e. the cell indicated by sl-IndirectPathCellIdentity in the received sl-IndirectPathAddChange) during path addition or change:
2> set the failureTypeIndirectPath as indirectPathAddChangeFailure;
The N3C remote UE shall set the indirect path failure type as follows:
1> if the UE initiates transmission of the IndirectPathFailureInformation message due to N3C connection failure:
2> set the failureTypeIndirectPath as n3c-Failure;
1> else if the UE initiates transmission of the IndirectPathFailureInformation message due to Uu radio link failure on N3C indirect path in accordance with clause 5.3.10.3:
2> set the failureTypeIndirectPath as relayUE-Uu-RLF;
1> if the UE initiates transmission of the IndirectPathFailureInformation message due to N3C Indirect path addition/change failure in accordance with clause 5.3.5.17.3.2a:
2> set the failureTypeIndirectPath as indirectPathAddChangeFailure.
NOTE: It is out of 3GPP scope how the remote UE detects N3C connection failure, or how the relay UE indicates Uu RLF to the remote UE on the N3C connection.

## 5.7.3c.4 Actions related to transmission of IndirectPathFailureInformation message

The UE shall set the contents of the IndirectPathFailureInformation message as follows:
1> set the failureTypeIndirectPath in accordance with 5.7.3c.3;
1> if the procedure was initiated to report SL indirect path failure:
2> set the sl-MeasResultServingRelay to include the measurement result for serving L2 U2N Relay UE if available;
2> for each measObjectRelay included in MeasConfig, and for which measurement results are available:
3> include an entry in sl-MeasResultsCandRelay;
1> else if the procedure was initiated to report N3C indirect path failure;
2> include n3c-relayUE-InfoList to report relay UE information with non-3GPP connection(s) if available;
1> submit the IndirectPathFailureInformation message to lower layers for transmission.

