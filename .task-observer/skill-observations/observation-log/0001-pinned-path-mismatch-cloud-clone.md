---
id: 1
title: "Pinned workspace path in CLAUDE.md does not exist in the cloud clone location"
status: open
type: open-source
skill: [task-observer]
proposes_skill: []
target_file: [CLAUDE.md]
siblings_checked: "none — no family registry exists in this workspace"
area: "activation block, pinned workspace path"
date: 2026-12-02
session_context: "cloud session cloned the repo to /home/claude/hnlenscontact1; block pins /home/user/hnlenscontact1/.task-observer"
parked_until:
resolved:
resolution:
reference:
commands_verified: "run — ls -d /home/user → No such file or directory"
next_actor: review
use_evidence:
escalated:
---

**Issue:** The activation block pins the workspace to an absolute path under /home/user, but this cloud session clones repositories under /home/claude. The parent did not resolve, so the protocol's folder-picker branch applied; the session instead created the workspace inside the clone at the same relative location.

**Suggested improvement:** Pin the workspace relative to the repository root (resolved from git at run time) or list both known clone roots in the block.

**Principle:** An absolute path pinned in a repository file is only stable where every environment clones to the same place; anchor to something every environment can resolve.
