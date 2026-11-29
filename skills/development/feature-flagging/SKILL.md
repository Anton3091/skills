---
name: feature-flagging
description: Design, implement, audit, or retire feature flags and controlled rollouts, including safe defaults, targeting, rollback, and lifecycle. Use when a task actually involves a feature flag or controlled release; do not introduce a flag by default for ordinary changes.
---
# Feature flagging

First inspect the existing implementation, configuration, deployment path and project instructions. Prefer the simplest suitable mechanism, including existing configuration, over a new flag platform. For small or single-user projects, use only the process the risk warrants.

For each relevant flag establish:
- Purpose and type: temporary release or experiment, operational switch, or lasting product configuration. Reuse the project's naming and management conventions; avoid mixing unrelated purposes in one flag.
- Scope, source of truth, default and behavior on unavailable or stale configuration. Choose a safe fallback for the actual failure mode; document propagation delay and how inconsistent values affect clients and servers. A UI flag is not an authorization boundary: enforce access on a trusted server when access is restricted.
- Who or what is targeted and whether assignments remain stable. Consider data privacy, persistence and interactions with other flags. Choose a rollout strategy proportional to the system and the size of its audience; avoid invented percentages, deadlines and monitoring guarantees.
- Verification of enabled and disabled paths, relevant failure and transition behavior, and targeted access where applicable. Test production behavior only within the authorized scope; report what actually ran.
- The monitoring signals, rollback procedure and its limits, including changes the flag cannot undo. For temporary flags, record a removal condition and clean up the unused branch when appropriate; keep durable operational switches only when justified. Verify code, configuration and live state separately.

For an audit, identify stale, conflicting or ownerless flags with evidence and propose actions without switching or deleting them. Current platform documentation and applicable cloud skills govern platform-specific implementation. Do not assume a feature flag platform, specific control plane, release schedule or instant propagation exists.

Adapted from https://github.com/rampstackco/claude-skills/tree/main/skills/feature-flagging (MIT; see LICENSE).
