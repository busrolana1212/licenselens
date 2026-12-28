# LicenseLens — corrected Portal resubmission v4 (copy one field at a time)

Do NOT submit until Lana says so / quota slot is open. Each field below is
separate and copy-ready; send one field per message, links alone.

## 1. Title
LicenseLens — Open-Source License Compatibility & Obligation Oracle

## 2. Notes (991 chars, limit 1000, links included)
LicenseLens checks if a component may be used as intended and if two may be combined. assess_component fetches the license (gl.nondet.web.render), classifies family, records ALLOWED/CONDITIONAL/FORBIDDEN/UNCLEAR with canonical duty_codes/risk; check_compatibility re-fetches both. Steward fix: validators must reproduce the exact canonical duty-code list for EVERY verdict incl COMPATIBLE/ALLOWED (leader [] vs validator [NOTICE] disagrees) on assess, compatibility and challenge; merged duties deterministically union both stored duties, material duties force CONDITIONAL, invalid/empty CONDITIONAL rejected. Studio v4: 13 tx FINISHED_WITH_RETURN/MAJORITY_AGREE; MIT+MIT COMPATIBLE [NOTICE], MIT+GPL CONDITIONAL [NOTICE,SOURCE_DISCLOSURE,SAME_LICENSE,NO_ADDITIONAL_RESTRICTIONS], public-domain pair COMPATIBLE [], CC-BY-NC FORBIDDEN, GPL challenge rejected. https://explorer-studio.genlayer.com/address/0x78a1E360bC4363Ad467E29E6dE11CeaaA2425FDE https://github.com/busrolana1212/licenselens

## 3. Explorer / contract evidence URL (add as Explorer/Studio evidence)
https://explorer-studio.genlayer.com/address/0x78a1E360bC4363Ad467E29E6dE11CeaaA2425FDE

## 4. GitHub repo URL (add as GitHub evidence)
https://github.com/busrolana1212/licenselens

## Evidence detail (not a form field)
- Contract: 0x78a1E360bC4363Ad467E29E6dE11CeaaA2425FDE (GenLayer Studio, chainId 61999)
- Deploy tx: 0x0e6d673eac6404f5e3ea48c3d810d2cbad7c979ed7076611aaad6755853347a3
- Steward case MIT+MIT COMPATIBLE [NOTICE]: tx 0xe5cd2d024cd99f861a92aca5f7bd83aa788d7880511d819423febab6f75d6bbf
- MIT+GPL CONDITIONAL full duty set: tx 0xb3416bf2dca2aac83bd85b8f58e2a7617babeac48b3e804f6feeddb07a4c8bd6
- Full test table/tx list: deployment.json and test_results_v4.json in repo.
- Honest estimate if accepted: 150-300 BP, not a promise.
