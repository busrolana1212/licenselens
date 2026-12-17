# LicenseLens — corrected Portal resubmission (copy one field at a time)

## 1. Title
LicenseLens — Open-Source License Compatibility & Obligation Oracle

## 2. Notes (974 chars)
LicenseLens checks whether a component may be used as intended, and whether two may be combined. assess_component fetches the license live (gl.nondet.web.render), classifies family, and records ALLOWED/CONDITIONAL/FORBIDDEN/UNCLEAR with canonical duty_codes, obligations, and risk. check_compatibility re-fetches both licenses: COMPATIBLE/CONDITIONAL/INCOMPATIBLE with merged duty_codes/conflicts. Corrected after steward feedback: CONDITIONAL is stored only when validators reproduce the exact canonical duty-code set, so SOURCE_DISCLOSURE cannot be dropped to notice-only. Anti-injection: fetched/user text is escaped JSON untrusted data. Studio v3 tests: 11 writes FINISHED_WITH_RETURN/MAJORITY_AGREE (7 assessments, 3 compatibility, 1 challenge); MIT+GPL CONDITIONAL duties NOTICE+SOURCE_DISCLOSURE+SAME_LICENSE+NO_ADDITIONAL_RESTRICTIONS. Contract 0xff424e8c891a27d400027c89df04290845af6d58, deploy tx 0xcbc5a2c3afe2a5aef7afbe6dadff59f1a1fc66a59412038542a76ebffdd04a72.

## 3. Explorer / contract evidence URL
https://explorer-studio.genlayer.com/address/0xff424e8c891a27d400027c89df04290845af6d58

## 4. GitHub repo URL
https://github.com/busrolana1212/licenselens
