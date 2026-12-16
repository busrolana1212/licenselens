# LicenseLens — Portal submission form (copy one field at a time)

## 1. Title
LicenseLens — Open-Source License Compatibility & Obligation Oracle

## 2. Notes (1134 chars)
LicenseLens checks whether a component may be used as intended, and whether two components may be combined. assess_component fetches the license text live (gl.nondet.web.render), classifies its family (permissive/weak/strong copyleft/noncommercial/proprietary/public domain), and records ALLOWED/CONDITIONAL/FORBIDDEN/UNCLEAR with obligations and a 0-100 risk score. check_compatibility re-fetches both licenses: COMPATIBLE/CONDITIONAL/INCOMPATIBLE with merged obligations and conflicts. challenge_assessment re-judges with a counter-source; reputation moves on flips. Validators must reproduce verdict+family (risk within 25). Anti-injection: fetched/user text is escaped JSON untrusted data; an injection in the component name was ignored (CC-BY-NC commercial = FORBIDDEN, risk 100). Studio tests, all FINISHED_WITH_RETURN: 7 assessments (MIT/Apache/GPL/AGPL/MPL/Unlicense/CC-BY-NC), 3 compatibility checks (MIT+Apache COMPATIBLE, MIT+GPL CONDITIONAL, GPL+CC-BY-NC INCOMPATIBLE), 1 challenge rejected. Contract 0xeeD970f44cC48B2BE1139f9Fe19Ae2C5F2F0Fb0c, deploy tx 0x7e02faf1a7e0b33421aeb6e215b375443e49f05a473105c090d85d1e99ebf572.

## 3. Explorer / contract evidence URL
https://explorer-studio.genlayer.com/address/0xeeD970f44cC48B2BE1139f9Fe19Ae2C5F2F0Fb0c

## 4. GitHub repo URL
https://github.com/busrolana1212/licenselens
