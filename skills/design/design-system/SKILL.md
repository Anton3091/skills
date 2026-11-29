---
name: design-system
description: Build, evolve, or audit a shared UI design system across screens or products, including tokens, reusable components, patterns, and their maintenance. Use for system-level consistency; a single page or component normally belongs to the relevant UI design or implementation skill.
---
# Design system

Start from the product's existing interface and platform conventions. Inspect applicable project instructions, source, shared styles and components; inspect the running interface where feasible. Identify actual repeated patterns, meaningful inconsistency and existing sources of truth before proposing a system. Respect the current product character and avoid adding a library, tooling or visual redesign without a reason and scope.

For the requested audit, plan or implementation:
- Map relevant foundations such as semantic colors, typography, spacing, shape and motion; identify how themes and platform appearance affect them. Reuse existing tokens where sensible. Do not invent a full token taxonomy for a small surface.
- Map repeated primitives, components and larger interaction patterns. Identify duplicate implementations, use sites, variations and accessibility or responsive gaps. Prioritize high-use problems and document intended behavior, states, keyboard/focus and assistive access where applicable.
- For a new or changing system, implement an appropriately small coherent set for real use cases. Clarify the source of truth, usage and extension rules; plan gradual adoption and compatibility for existing users. Add versioning or governance only when the project needs it.
- For an audit, distinguish observed facts and unverified assumptions; give prioritized evidence-backed changes and tradeoffs. An audit alone does not authorize implementation.
- Verify representative rendered views, interaction states, relevant themes and sizes using the project's tools. Report what was checked and remaining gaps.

Compose with existing skills when relevant: frontend-design and design-taste-frontend for web visual direction, build-web-apps:shadcn for shadcn, React best practices for React, apple-design and appropriate build-macos-apps or build-ios-apps skills for native Apple UI. Follow native platform controls and conventions for SwiftUI; do not impose web token or Storybook practices on native apps. Do not mandate Figma or an external component library.

Adapted from https://github.com/rampstackco/claude-skills/tree/main/skills/design-system (MIT; see LICENSE).
