# TS 38.331 v19.3.0 — 5.5a.2 Release of Logged Measurement Configuration

## 5 Procedures



## 5.5a Logged Measurements



## 5.5a.2 Release of Logged Measurement Configuration



## 5.5a.2.1 General

The purpose of this procedure is to release the logged measurement configuration as well as the logged measurement information.

## 5.5a.2.2 Initiation

The UE shall initiate the procedure upon receiving a logged measurement configuration in same or another RAT. The UE shall also initiate the procedure upon power off or upon deregistration.
The UE shall:
1> stop timer T330, if running;
1> if stored, discard the logged measurement configuration as well as the logged measurement information, i.e. release the UE variables VarLogMeasConfig and VarLogMeasReport.

