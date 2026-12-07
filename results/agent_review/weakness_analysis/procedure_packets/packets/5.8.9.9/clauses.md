# TS 38.331 v19.3.0 — 5.8.9.9 Uu message transfer in sidelink

## 5 Procedures



## 5.8 Sidelink



## 5.8.9 Sidelink RRC procedure



## 5.8.9.9 Uu message transfer in sidelink



## 5.8.9.9.1 General

Figure 5.8.9.9.1-1: Uu message transfer in sidelink
The purpose of this procedure is to transfer Paging message and System Information from the L2 U2N Relay UE to the L2 U2N Remote UE (in case of single hop) or to the Child UE (in case of multi hop) in RRC_IDLE/RRC_INACTIVE.

## 5.8.9.9.2 Actions related to transmission of UuMessageTransferSidelink message

The L2 U2N Relay UE initiates the Uu message transfer procedure when at least one of the following conditions is met:
1> upon receiving Paging message related to the connected L2 U2N Remote UE or the Child UE from network or Parent relay UE (including Paging message within RRCReconfiguration message);
1> upon acquisition of the SIB(s) requested by the connected L2 U2N Remote UE or by the Child UE (as indicated in sl-RequestedSIB-List in the RemoteUEInformationSidelink) or upon receiving the updated SIB(s) from network or Parent relay UE which has been requested by the connected L2 U2N Remote UE or by the Child UE;
1> upon acquisition of the posSIB(s) requested by the connected L2 U2N Remote UE or by the Child UE (as indicated in sl-RequestedPosSIB-List in the RemoteUEInformationSidelink) or upon receiving the updated posSIB(s) from network or Parent relay UE which have been requested by the connected L2 U2N Remote UE or by the Child UE;
1> upon unsolicited SIB1 forwarding to the connected L2 U2N Remote UE or by the Child UE or upon receiving the updated SIB1 from network or Parent relay UE;
For each associated L2 U2N Remote UE or for each associated Child UE, the L2 U2N Relay UE shall set the contents of UuMessageTransferSidelink message as follows:
1> include sl-PagingDelivery if the Paging message received from network or Parent relay UE containing the ue-Identity of the L2 U2N Remote UE or Child UE;
1> include sl-SIB1-Delivery if any of the conditions for initiating Uu message transfer procedure related to SIB1 are met;
1> include sl-SystemInformationDelivery if any of the conditions for initiating Uu message transfer procedure related to System Information are met;
1> submit the UuMessageTransferSidelink message to lower layers for transmission.
NOTE: The L2 U2N Relay UE may perform unsolicited forwarding of SIB1 to the L2 U2N Remote UE or to the Child UE based on UE implementation. A L2 U2N Remote UE configured with MP does not apply the SIB1 received from the L2 U2N Relay UE on the indirect path, if any.

## 5.8.9.9.3 Reception of the UuMessageTransferSidelink by the L2 U2N Remote UE

Upon receiving the UuMessageTransferSidelink message, the L2 U2N Remote UE shall:
1> if sl-PagingDelivery is included:
2> perform the paging reception procedure as specified in clause 5.3.2.3;
1> if sl-SystemInformationDelivery and/or sl-SIB1-Delivery is included:
2> perform the actions specified in clause 5.2.2.4.

## 5.8.9.9.4 Reception of the UuMessageTransferSidelink by the L2 Intermediate U2N Relay UE

Upon receiving the UuMessageTransferSidelink message from the connected L2 U2N Parent Relay UE, the L2 Intermediate U2N Relay UE shall:
1> if sl-PagingDelivery contains the ue-Identity of the child UEs:
2> consider the paging message of the child UE is received;
2> perform the actions specified in clause 5.8.9.9.2;
1> if sl-SystemInformationDelivery requested by the child UEs and/or sl-SIB1-Delivery is included:
2> consider the SIBs (other than SIB1) requested by the child UE is acquired;
2> perform the actions specified in clause 5.8.9.9.2;

