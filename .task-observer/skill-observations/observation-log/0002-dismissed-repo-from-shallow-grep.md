---
id: 2
title: "Dismissed a third-party repo with conclusions drawn from grepping one branch's docs"
status: open
type: open-source
skill: [be-ambitious]
proposes_skill: []
target_file: []
siblings_checked: "none — no skill family registered; be-ambitious stands alone"
area: "evaluating a tool or repo the user proposes"
date: 2026-12-01
session_context: "User asked whether to install a multi-agent trading research repo for Vietnamese stocks"
parked_until:
resolved:
resolution:
reference:
commands_verified: none
next_actor: review
use_evidence:
escalated:
---

**Issue:** Asked whether to install a repo, the agent read the README of the default branch, grepped its docs for the target market, and advised against it with four claims (cannot run with this model, no coverage of the market, no backtest, same as single-agent picking). Three were wrong or unsupported: an older branch is a pluggable Python framework that runs with the model, has a decision-scoring backtest, and a data-vendor router where a local market source fits in ~150 lines. The user corrected it and asked to adapt rather than reject.

**Suggested improvement:** In be-ambitious (Depth: "challenge what everyone believes"), add: before judging a tool for a new setting, list its branches/versions and its extension points (vendor/plugin interfaces), and state each verdict as tested or untested; prefer "here is what adapting it takes, and the test that would decide" over a verdict.

**Principle:** "Not supported out of the box" is not "unsuitable". Judge a tool on whether it can be adapted and then measured, and label untested claims as guesses.
