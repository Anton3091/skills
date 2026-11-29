---
name: qa-testing
description: Verify a web page, feature, or site before or after release using risk-scaled smoke, standard, or broader regression checks. Use for a requested QA pass, post-deploy verification, or release validation; use specialist skills for deep accessibility, security, performance, or code audits.
---
# QA testing

Choose the verification depth based on the requested outcome, change and risk, then state the expected user flow and environment. After an authorized deployment, verify the actual deployed site and version when possible; distinguish local, preview and production evidence. Do not imply that a QA request authorizes deployment or production mutations.

- **Smoke:** confirm the target loads, the changed behavior and primary user path work, and obvious runtime or network failures are absent where observable.
- **Standard:** add relevant error, empty and loading states; visual checks on representative screen sizes; keyboard and basic accessibility; and checks for regressions around the changed flow.
- **Broader release/regression:** select a matrix of critical flows, browsers, devices, accounts, states and integrations according to real risks and available access. Assess accessibility, performance and public-page metadata at the appropriate depth; use specialized skills for a substantive audit.

Use the available browser or app tools and the project's existing tests. For rendered web tasks, compose with build-web-apps:frontend-testing-debugging and follow its browser and verification workflow when applicable. Use web-perf for performance profiling and codex-security only when a security audit is requested or genuinely needed. Test observable user actions, not just page markup or HTTP success. Avoid sending messages, real purchases, destructive changes or other external side effects unless explicitly authorized; use safe test data or report the untested path.

For public search-facing pages, examine metadata, canonical links, indexing and structured data where applicable. Do not impose marketing SEO checks on internal apps. Headline counts, fixed title lengths, audit scores and cross-browser availability are context-dependent, not universal pass criteria. Allow lazy-loaded images time to load before calling them broken; distinguish decorative images with empty alt text from missing descriptions.

Summarize the environment, paths and outcomes tested, failures with reproduction evidence, and material limitations. Never claim a browser, device, flow, deployment or accessibility standard was verified without evidence. Save a separate report only when requested or useful in the project workflow.

Adapted from https://github.com/rampstackco/claude-skills/tree/main/skills/qa-testing (MIT; see LICENSE).
