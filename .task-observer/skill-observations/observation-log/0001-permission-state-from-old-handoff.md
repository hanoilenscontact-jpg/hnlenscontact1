---
id: 1
title: "Reported a permission state (GitHub push denied) from a previous session's handoff without probing in this session"
status: open
type: open-source
skill: []
proposes_skill: []
target_file: [CLAUDE.md]
siblings_checked: "none — no skill family; the right home is the project instructions file"
area: "session start / capability checks"
date: 2026-12-01
session_context: "HMM regime study for the 52-week-high strategy; delivering results to the repo"
parked_until:
resolved:
resolution:
reference:
commands_verified: none
next_actor: review
use_evidence:
escalated:
---

**Issue:** At the end of a study the agent told the user it "could not push to GitHub because the previous session was denied write access", citing the handoff note. It had not attempted the push or a permission request in this session. The user asked why an earlier session's result was used. When the agent then asked, the permission was granted after the user approved, and the push succeeded.

**Suggested improvement:** Add to the project instructions: a capability or permission state (push access, connector, device link) recorded in a handoff is a hint, never a result; before reporting it, probe it in the current session (request access once / attempt the action) and report what this session observed.

**Principle:** Access states are per-session facts. A note from an earlier session can tell you what to try first, but never what to report.
