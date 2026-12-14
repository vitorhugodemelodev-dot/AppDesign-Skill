---
name: app-design-architecture
description: Plans, creates, implements, and reviews design, UX, and architecture for web, mobile, and desktop apps. Use to turn references into a visual system (DESIGN.md), define flows and interactions, evaluate prototypes and real or simulated features, design surfaces, and audit accessibility, recovery, and architecture.
metadata:
  version: "1.3.0"
  language: en
---

# App design and architecture

Turn the central task into an interface with a clear point of view and a sustainable implementation. Visuals help with first impressions; perceived quality is demonstrated through use, transitions, and failures.

## Non-negotiable rules

- Understand the audience, task, context, platforms, brand, and constraints. For existing projects, inspect the interface, flows, design system, and stack before proposing changes. Preserve patterns, contracts, and data unless changes are authorized.
- One dominant task per screen, with a primary action when applicable. Keep secondary actions and essential information accessible.
- A coherent system: by default, one typeface family, one icon set, one spacing scale, and shared semantic tokens. Justify exceptions; font fallbacks are not a second system.
- Read `DESIGN.md` or the equivalent system **before every new or modified screen**. For substantial work without an existing source, create `DESIGN.md` in the authorized destination using `assets/design-template.md`. If code and documentation diverge, identify and resolve the divergence instead of creating another pattern.
- For important actions, explain what happened, what was preserved, and what to do next. Offer undo when reversal is real; explain consequences before confirming a high-impact irreversible action. Do not present an unknown state as success or definitive failure.
- Separate observation, hypothesis, and decision. Do not invent metrics, sources, screens, integrations, or tests. Do not copy competitors' identities or depend on a particular vendor or framework.
- Prioritize accessibility, privacy, and control over effects and retention. Do not force sound, data collection, or notifications; do not use guilt or false urgency. Identify prototypes, fictional data, and missing integrations.

## Workflow

1. **Diagnosis.** Identify the core task, context (including whether it takes place outside the app), current problem, and success criterion. Inspect what exists. Ask only about gaps that prevent a safe decision; label the rest as hypotheses.
2. **Research and differentiation.** Select relevant references, collect comparable screens, extract visual rules, separate useful conventions from gaps, and propose an original signature. Do not infer behavior from a static image: record missing information, asset rights, and hypotheses; convert principles into original tokens and components. Choose between Quiet, Character, Atmosphere, Data, and Loud; adopt a secondary genre only with an explicit role. See `references/research-and-genres.md` and `references/mobile-prototypes-and-evaluation.md`.
3. **Product and surfaces.** Map the journey, navigation, states, and highest-risk points. Define each screen's objective, information, action, and exit. When value lies in the context of use, design the widget/live activity first, notification second, and app last. See `references/surfaces-and-notifications.md`.
4. **Interaction and visual system.** Turn decisions into `DESIGN.md`: tokens, variants, hierarchy, signature, responsive formats, voice, and motion. For mobile, specify navigation, gestures, feedback, accessible alternatives, and fallbacks; check support in current documentation. Cover empty, waiting, error, success, offline, permissions, and partial or uncertain outcomes where applicable. See `references/ux-and-accessibility.md` and `references/perceived-quality.md`.
5. **Technical architecture.** Choose the simplest solution suited to real requirements. Separate UI, state, domain, and data; define the source of truth, contracts, validation, persistence, access controls, failures, performance, and tests. Record alternatives and review triggers. See `references/architecture.md` and `assets/architecture-template.md`.
6. **Construction.** Implement the core flow end to end, including recovery, before polishing. For significant features, maintain a matrix of promise, data source, behavior, persistence, security, evidence, and status: verified within scope, implemented without verification, simulated, or unavailable. Clearly identify simulations; a password screen does not prove authentication. If there is a product site, align identity and promises with real features and links. See `references/mobile-prototypes-and-evaluation.md`.
7. **Validation and delivery.** Walk through continuous journeys, including return visits, and simulate failures in an authorized environment when available. Check consistency, recovery, accessibility, contracts, and negative paths in the critical flow. When requested or justified, evaluate with and without the skill under equivalent conditions using a rubric, evidence, and limitations. Run relevant lint, build, and tests. List files, decisions, actual results, and outstanding work; do not claim a visual review or test that was not performed. See `references/validation.md`.

## Modes of use

- **New app:** full workflow proportional to scope, with visual direction, journey, architecture, and implementation only if requested.
- **Redesign:** provide evidence of problems; preserve journeys and contracts and document migration. For an isolated piece, use the existing system without redoing the entire language.
- **Audit:** do not edit by default. Report evidence/location, severity, impact, recommendation, and test; distinguish static review from actual observation.
- **Architecture only:** highlight boundaries, contracts, risks, and alternatives; do not assume scale, dependencies, or unidentified obligations.

## On-demand support

- `references/sources.md`: technical and normative references.
- `examples/habit-app-example.md`: visual direction, signature, and surfaces applied to a hypothetical case.
- `evaluations/scenarios.md`: cases for evaluating the skill's decisions, limits, and behavior.
