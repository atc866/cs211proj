# TS 38.331 v19.3.0 — 5.7.9 Mobility history information

## 5 Procedures



## 5.7 Other



## 5.7.9 Mobility history information



## 5.7.9.1 General

This procedure specifies how the mobility history information is stored by the UE, covering RRC_IDLE, RRC_INACTIVE and RRC_CONNECTED and released by the UE upon deregistration as specified in TS 23.502 [43].

## 5.7.9.2 Initiation

If the UE supports storage of mobility history information, the UE shall:
1> If the UE supports PSCell mobility history information and upon addition of a PSCell:
2> include an entry in visitedPSCellInfoList in variable VarMobilityHistoryReport possibly after performing the following, if necessary:
3> if visitedPSCellInfoListReport is available in the visitedCellInfoList in variable VarMobilityHistoryReport:
4> for the oldest PCell entry in visitedCellInfoList including visitedPSCellInfoListReport;
5> remove the oldest entry in the visitedPSCellInfoListReport;
3> else:
4> remove the oldest entry in visitedPSCellInfoList in variable VarMobilityHistoryReport;
2> for the included entry:
3> set the field timeSpent of the entry according to following:
4> if this is the first PSCell entry for the current PCell since entering the current PCell in RRC_CONNECTED:
5> include the entry as the time spent with no PSCell since entering the current PCell in RRC_CONNECTED;
4> else:
5> include the time spent with no PSCell since last PSCell release since entering the current PCell in RRC_CONNECTED;
1> If the UE supports PSCell mobility history information and upon change, or release of a PSCell while being connected to the current PCell, or upon release of a PSCell while entering 'camped normally' state or 'any cell selection' state or 'camped on any cell' state:
2> include an entry in visitedPSCellInfoList of the variable VarMobilityHistoryReport possibly after performing the following, if necessary:
3> if visitedPSCellInfoListReport is available in the visitedCellInfoList in variable VarMobilityHistoryReport:
4> for the oldest PCell entry in visitedCellInfoList including visitedPSCellInfoListReport;
5> remove the oldest entry in the visitedPSCellInfoListReport;
3> else:
4> remove the oldest entry in visitedPSCellInfoList in variable VarMobilityHistoryReport;
2> for the included entry:
3> if the global cell identity of the previous PSCell is available:
4> include the global cell identity of that cell in the field visitedCellId of the entry;
3> else:
4> include the physical cell identity and carrier frequency of that cell in the field visitedCellId of the entry;
3> if the PSCell is changed or released while being connected to the current PCell, or if the PSCell is released while entering 'camped normally' state in the same serving cell which was previously the PCell:
4> set the field timeSpent of the entry as the time spent in the previous PSCell while being connected to the current PCell/serving cell;
4> if the UE supports storing and reporting SCG activation information in mobility history information:
5> set the field scgActiveDuration of the entry to the accumulated time spent in the previous PSCell with SCG state set to activated during the stay in the PSCell while being connected to the current PCell/serving cell, if available;
3> if the PSCell is released while entering 'any cell selection' state or 'camped on any cell' state from a suitable cell in RRC_CONNECTED state in NR or LTE, or if the PSCell is released while entering 'camped normally' state while previously in RRC_CONNECTED state in a PCell different from the current serving cell:
4> set the field timeSpent of the entry as the time spent in the previous PSCell while being connected to the previous PCell;
4> if the UE supports storing and reporting SCG activation information in mobility history information:
5> set the field scgActiveDuration of the entry to the accumulated time spent in the previous PSCell with SCG state set to activated during the stay in the PSCell while being connected to the previous PCell, if available ;
1> Upon change of suitable cell, consisting of PCell in RRC_CONNECTED (for NR or E-UTRA cell) or serving cell in RRC_INACTIVE (for NR cell) or in RRC_IDLE (for NR or E-UTRA cell), to another NR or E-UTRA cell, or when entering 'any cell selection' state from 'camped normally' state in NR or LTE or when entering 'any cell selection' state or 'camped on any cell' state from a suitable cell in RRC_CONNECTED state in NR or LTE:
NOTE: Change of suitable cell encompasses also simultaneous change of serving cell and RRC state change.
2> include an entry in visitedCellInfoList of the variable VarMobilityHistoryReport possibly after removing the oldest entry, if necessary, according to following:
3> if the global cell identity of the previous PCell/serving cell is available:
4> include the global cell identity of that cell in the field visitedCellId of the entry;
3> else:
4> include the physical cell identity and carrier frequency of that cell in the field visitedCellId of the entry;
3> set the field timeSpent of the entry as the time spent in the previous PCell/serving cell;
3> if the UE supports PSCell mobility history information and if the UE continues to be connected to the same PSCell during the change of the PCell in RRC_CONNECTED; or
3> if the UE supports PSCell mobility history information and if the UE changes PSCell at the same time as the change of the PCell in RRC_CONNECTED; or
3> if the UE supports PSCell mobility history information and if the PSCell is released at the same time as the change of the PCell in RRC_CONNECTED:
4> include an entry in visitedPSCellInfoList of the variable VarMobilityHistoryReport possibly after performing the following, if necessary:
5> if visitedPSCellInfoListReport is available in the visitedCellInfoList in variable VarMobilityHistoryReport:
6> for the oldest PCell entry in visitedCellInfoList including visitedPSCellInfoListReport;
7> remove the oldest entry in the visitedPSCellInfoListReport;
5> else:
6> remove the oldest entry in visitedPSCellInfoList in variable VarMobilityHistoryReport;
4> for the included entry:
5> if the global cell identity of the PSCell (in case the UE continues to be connected to the same PSCell) or the previous PSCell (in case the UE changes PSCell, or in case PSCell is released) is available:
6> include the global cell identity of that cell in the field visitedCellId of the entry;
5> else:
6> include the physical cell identity and carrier frequency of that cell in the field visitedCellId of the entry;
5> set the field timeSpent of the entry as the time spent in the PSCell, while being connected to previous PCell;
5> if the UE supports storing and reporting SCG activation information in mobility history information:
6> set the field scgActiveDuration of the entry to the accumulated time spent in the PSCell with SCG state set to activated while being connected to the previous PCell, if available;
3> if the UE supports PSCell mobility history information and if the UE was not configured with a PSCell at the time of change of PCell in RRC_CONNECTED; or
3> if the UE supports PSCell mobility history information and if the UE was not configured with a PSCell at the time of entering 'camped normally' state while previously in RRC_CONNECTED state in a PCell different from the current serving cell; or
3> if the UE supports PSCell mobility history information and if the UE was not configured with a PSCell at the time of entering 'any cell selection' state or 'camped on any cell' state from a suitable cell in RRC_CONNECTED state in NR or LTE:
4> include an entry in visitedPSCellInfoList in variable VarMobilityHistoryReport after performing the following, if necessary;
5> if visitedPSCellInfoListReport is available in the visitedCellInfoList in variable VarMobilityHistoryReport:
6> for the oldest PCell entry in visitedCellInfoList including visitedPSCellInfoListReport;
7> remove the oldest entry in the visitedPSCellInfoListReport;
5> else:
6> remove the oldest entry in visitedPSCellInfoList in variable VarMobilityHistoryReport;
4> for the included entry:
5> set the field timeSpent of the entry as the time without PSCell according to the following:
6> if the UE experienced a PSCell release since entering the previous PCell in RRC_CONNECTED:
7> include the time spent with no PSCell since last PSCell release since entering the previous PCell in RRC_CONNECTED;
6> else:
7> include the time spent with no PSCell since entering the previous PCell in RRC_CONNECTED;
3> if the UE supports PSCell mobility history information and if visitedPSCellInfoList exists in VarMobilityHistoryReport:
4> include visitedPSCellInfoList in VarMobilityHistoryReport in the visitedPSCellInfoListReport within the entry of the visitedCellInfoList associated to the latest PCell entry;
4> remove visitedPSCellInfoList from the variable VarMobilityHistoryReport;
1> if the UE supports PSCell mobility history information and upon entering 'camped normally' state in NR (in RRC_IDLE or RRC_INACTIVE) or E-UTRA (in RRC_IDLE) while previously in RRC_CONNECTED state NR or LTE in the same serving cell which was previously the PCell while not connected to a PSCell:
2> include an entry in visitedPSCellInfoList in variable VarMobilityHistoryReport after performing the following, if necessary;
3> if visitedPSCellInfoListReport is available in the visitedCellInfoList in variable VarMobilityHistoryReport:
4> for the oldest PCell entry in visitedCellInfoList including visitedPSCellInfoListReport;
5> remove the oldest entry in the visitedPSCellInfoListReport;
3> else:
4> remove the oldest entry in visitedPSCellInfoList in variable VarMobilityHistoryReport;
2> for the included entry:
3> set the field timeSpent of the entry as the time without PSCell according to the following:
4> if the UE experienced a PSCell release since entering the current serving cell in RRC_CONNECTED:
5> include the time spent with no PSCell since last PSCell release after entering the current serving cell in RRC_CONNECTED;
4> else:
5> include the time spent with no PSCell since entering the current serving cell in RRC_CONNECTED;
1> upon entering 'camped normally' state in NR (in RRC_IDLE or RRC_INACTIVE) or E-UTRA (in RRC_IDLE) while previously in 'any cell selection' state or 'camped on any cell' state in NR or LTE:
2> include an entry in visitedCellInfoList in variable VarMobilityHistoryReport possibly after removing the oldest entry, if necessary, according to following:
3> set the field timeSpent of the entry as the time spent in 'any cell selection' state and/or 'camped on any cell' state in NR or LTE.

## 5.7.9.3 Release of Mobility History Information

If the UE supports storage of mobility history information, the UE shall:
1> if stored, discard the mobility history information, i.e. release the UE variable VarMobilityHistoryReport upon deregistration from the network as specified in TS 23.502 [43].

