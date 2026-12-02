---
id: 3
title: "Round-1 pass criterion drifted from the research prompt (beat ETF VN30 + trial penalty) to beat-random z>=2"
status: actioned
type: internal
skill: []
proposes_skill: []
target_file: [research/20261202_doi_nghien_cuu/prompt_1_nghien_cuu.txt, research/DANH_SACH_CHUNG_KET.md]
siblings_checked: "none — no family registry exists; target is the project research prompt, not a skill"
area: "tieu_chi_dat, Vong 1"
date: 2026-12-02
session_context: "Research sessions 02/12/2026 (B1, B3, F11, A4, C3, A3): each LUAT_CHOT_TRUOC copied 'giống các họ trước' — beat random, win > half the years, z >= 2 — and F11/C3 were put on the finalist list"
parked_until:
resolved: 2026-12-02
resolution: "target_file prompt_1 and template: prompt tieu_chi_dat now holds the 5-condition round-1 rule; research/MAU_LUAT_CHOT_TRUOC.md quotes it verbatim; research/lib/vong1.py computes all five on matched windows (commit db773a5). No skill: list entries."
reference: "research/20261202_doi_nghien_cuu/prompt_1_nghien_cuu.txt lines 75-77"
commands_verified: "run — grep of prompt_1_nghien_cuu.txt shows Vong 1 requires beating ETF VN30 over the test years, beating ETF and random in most years, and surviving the trial-count penalty"
next_actor: review
use_evidence:
escalated:
---

**Issue:** The research prompt fixes round 1 as: after fees, total over the test years beats ETF VN30; beats ETF and the random control in most test years; still passes after penalising for the number of trials. The pre-registration files written during the day copied a weaker, self-propagated criterion ("as previous families": beat random, > half the years, z >= 2) and never checked it against the prompt. F11 (5.5%/yr vs VN-Index 10.1%) and C3 were listed as round-1 passes; under the prompt they fail. The user caught it indirectly by rejecting both as worse than a bank deposit.

**Suggested improvement:** The LUAT_CHOT_TRUOC template should quote the round-1 criterion from the prompt verbatim instead of referencing "previous families", and the run script should compute the prompt's tests (vs ETF/VN-Index, trial penalty) so a pass line cannot print without them.

**Principle:** A pass criterion copied forward by reference ("same as last time") drifts from its source; pre-registrations must quote the governing rule, and the code must test that rule, not a remembered summary of it.
