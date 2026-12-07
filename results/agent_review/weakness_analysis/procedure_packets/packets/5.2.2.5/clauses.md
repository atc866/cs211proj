# TS 38.331 v19.3.0 — 5.2.2.5 Essential system information missing

## 5 Procedures



## 5.2 System information



## 5.2.2 System information acquisition



## 5.2.2.5 Essential system information missing

The UE shall:
1> if in RRC_IDLE or in RRC_INACTIVE or in RRC_CONNECTED while T311 is running:
2> if the UE is unable to acquire the MIB or SIB1:
3> consider the cell as barred in accordance with TS 38.304 [20];
3> perform cell re-selection to other cells on the same frequency as the barred cell as specified in TS 38.304 [20].
NOTE 1: The SIB19 is essential for NTN access. If UE is unable to acquire the SIB19 for NTN access, the action is up to UE implementation (e.g., cell re-selection to other cells).
NOTE 2: The SIB22 is essential for ATG access. If UE is unable to acquire the SIB22 for ATG access, the action is up to UE implementation (e.g., cell re-selection to other cells).

