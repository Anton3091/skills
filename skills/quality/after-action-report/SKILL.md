---
name: after-action-report
description: Conduct an evidence-based retrospective or post-incident review of a completed incident, release, or project. Use when the user asks what happened, what was learned, or how to prevent recurrence; for an active incident, prioritize the active investigation and response.
---
# After-action report

Produce a proportionate, blameless review that helps decide what to do next. This also fits solo infrastructure work; do not require a meeting, participants, a deadline, or a separate document.

1. Establish the event, scope, time zone, impact, current status, and questions. Inspect available primary evidence appropriate to the task: logs, changes, monitoring, commands and project records. Respect project instructions and access boundaries; do not connect to infrastructure or use secrets unless the request and applicable rules permit it.
2. Reconstruct the relevant timeline with source references and timestamps when available. Separate directly observed facts, reasonable inferences, competing hypotheses and unknowns. Note conflicting or missing evidence and time uncertainty. Do not claim an impact, a root cause, recovery or stability that the evidence does not establish.
3. Explain the causal chain and contributing conditions, detection and recovery. Use techniques such as five whys only where evidence supports each step; multiple causes or an unresolved cause are valid outcomes. Distinguish changes in code, deployment, live configuration and observed user experience.
4. Record what helped, what hindered and practical lessons. Prioritize a small set of specific follow-up actions with expected effect and how to verify it. Include an owner or date only if actually known or requested. Separate completed work from recommendations and untested plans.
5. Scale the output to the incident and user request. Usually report outcome and impact, timeline, evidence and uncertainty, lessons, and next actions. For VPN or infrastructure issues distinguish machine probes from end-to-end client experience. Avoid blame, invented details and unnecessary personal or sensitive data.

Use existing project records and the user's chosen destination. Saving lasting knowledge, creating tickets or sending messages requires the applicable scope and authorization; do not imply that a retrospective authorizes those actions. If a Notion record is requested, use the relevant available Notion skill.

Adapted from https://github.com/rampstackco/claude-skills/tree/main/skills/after-action-report (MIT; see LICENSE).
