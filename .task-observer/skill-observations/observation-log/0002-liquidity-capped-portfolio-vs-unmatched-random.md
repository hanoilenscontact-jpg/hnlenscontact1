---
id: 2
title: "Event portfolios capped to top-N by liquidity were judged against a random draw from the whole universe"
status: open
type: open-source
skill: []
proposes_skill: []
target_file: [research/README.md, research/20261129_ssrn_dot2/code/common2.py]
siblings_checked: "none — no family registry exists; target is a project methodology file, not a skill"
area: "control portfolio for event/signal strategies that pick top-N by liquidity"
date: 2026-12-02
session_context: "Research round 02/12/2026 (A4, C3, A3 and earlier B1, B3): each picked the 20 most liquid stocks in the signal set and compared against plan_random_matched over the whole eligible universe"
parked_until:
resolved:
resolution:
reference: "research/20261202_a4_c3_a3/out/kiem_tra_thanh_khoan.md"
commands_verified: "run — kiem_tra_thanh_khoan.py: top-20-by-liquidity with no signal gave z -3.67 (2010-2022) vs the same random control"
next_actor: review
use_evidence:
escalated:
---

**Issue:** The pre-registered control for several families was a random draw (matched turnover) from the whole eligible universe, while the strategy itself kept only the 20 most liquid names of its signal set. A diagnostic run showed the selection rule alone (top 20 by liquidity, no signal) scores z −3.67 against that control. A4's "avoid" verdict (z −3.89) was therefore indistinguishable from the selection rule, and buy-side families (B1 z 1.65, B3 z 1.68, A3 z 1.47, C3 z 2.57) were measured against a control that is easier to lose to than the one they actually face.

**Suggested improvement:** For any family whose portfolio is capped by a secondary sort (liquidity, size), the pre-registered control must apply the same secondary sort to a signal-free set (or draw randomly within matching liquidity buckets). Put this in the research rules template and add a helper beside plan_random_matched.

**Principle:** A control portfolio must share every selection step of the strategy except the signal itself; a random draw that skips a selection step the strategy applies measures the selection step, not the signal.

**Follow-up (same day):** a liquidity-decile matched control (research/20261202_moc_thanh_khoan) moved B1 from z 1.65 to 1.70 and A3 from 1.47 to 1.77 — the bias was real but small for these two; the decile control itself still left top-20-by-liquidity at z −1.75, so decile matching is too coarse at the extreme of the distribution.
