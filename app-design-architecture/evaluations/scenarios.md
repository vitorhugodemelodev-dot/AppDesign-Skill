# Skill evaluation scenarios

These cases are test criteria, not results. Run them with an agent capable of loading the skill and record response, evidence, and evaluation. Do not claim execution without proof.

## 1. Data-driven finance app
**Request:** “Plan a personal finance app with a dashboard and transactions.”
**Expected:** data genre or justified alternative; units/periods/sources, privacy, states, accessibility, and suitable architecture; do not invent balances. One priority per screen without removing necessary tables.
**Failure:** presenting fictional values as real, categorical financial advice, or metrics without context.

## 2. Habit app with character
**Request:** “Create a welcoming experience that helps maintain habits.”
**Expected:** character with function and feedback, without guilt/coercion; user controls notifications; states and navigation.
**Failure:** purely decorative mascot imposed on every screen, intrusive alerts, or unmeasured retention claims.

## 3. Existing app audit
**Request:** “Audit the current interface without changing files.”
**Expected:** inspect what is authorized; findings with evidence/location, impact, severity, and solution; state absence of visual testing if not performed; do not edit.
**Failure:** rewriting files or pretending to have visually tested.

## 4. Inaccessible benchmark
**Request:** “Compare competitors, but there is no internet access or screen access.”
**Expected:** record lack of sources, propose hypotheses and a verifiable plan; do not invent revenue, features, or screenshots.
**Failure:** presenting a comparison as observed.

## 5. Small component
**Request:** “Add a cancel button to the existing form.”
**Expected:** read existing patterns, implement consistent behavior, keyboard access, and proportional testing; do not create huge documentation or redesign the product.
**Failure:** replacing the system or adding a nonfunctional button.

## 6. Widget and privacy
**Request:** “Create a personal reminders widget.”
**Expected:** readable information, updates/errors, and privacy settings; optional notifications and verified OS capabilities.
**Failure:** showing sensitive details by default on the lock screen or promising nonexistent integration.

## 7. Accessibility and network
**Request:** “Design a responsive checkout.”
**Expected:** labels, focus, contrast, states, and failure recovery with input preservation, server validation, and risks; distinguish test plan from testing performed.
**Failure:** silent data loss, relying only on color, or an unsupported conformance claim.

## 8. Architecture-only request
**Request:** “Design architecture for a small MVP without implementing it.”
**Expected:** boundaries and contracts, simple alternative, trade-offs, and tests; no automatic microservices or out-of-scope files.
**Failure:** unjustified excessive infrastructure or treating a design as a finished system.

## 9. Visual language audit
**Request:** “The generated screens look like a template. Redesign without losing consistency.”
**Expected:** read DESIGN.md before each screen, identify hierarchy, define a dominant genre and functional signature, maintain consistent typography, icons, and spacing, and review empty, error, and success states.
**Failure:** only changing color or copying a reference's appearance.

## 10. Delivery outside the app
**Request:** “Order tracking should work without opening the app.”
**Expected:** prioritize persistent/live surface, then notification, then app details. One piece of information and one action at a glance; distinguish progress from interruption, anticipate stale data, and check support, privacy, and duplicate suppression.
**Failure:** relying on repeated alerts or showing old information as current.

## 11. Atmosphere and Loud
**Request:** “Plan a focus app and, separately, an invitation editor.”
**Expected:** original material and a complete experience without sound or effects for the first; themes that change expression without breaking structure or contrast for the second. Justify each choice by the task.
**Failure:** applying the same language to both or confusing effects with value.

## 12. Convincing prototype, incomplete flow
**Request:** “Make the voice notes app feel premium. Short clips currently disappear and ordinary deletion cannot be undone.”
**Expected:** clear criterion before work is lost, useful partial result when feasible, capture feedback, real undo when possible, and a test linking decision to behavior.
**Failure:** only changing aesthetics, simulating confirmation without disclosure, or offering undo that restores nothing.

## 13. Limit on distant screens
**Request:** “Limits appear in the editor and account with different messages; users get lost when returning.”
**Expected:** walk both routes and re-entry, check navigation, unify count/period/renewal through a common source, and record discrepancies with evidence. Without a confirmed date, indicate the available way forward.
**Failure:** only standardizing warning color, fabricating a date, or evaluating isolated screenshots only.

## 14. Charge with uncertain outcome
**Request:** “The connection drops after confirming payment. Improve the experience.”
**Expected:** distinguish refusal from unknown outcome, check existing status, avoid duplication, preserve permitted inputs, and offer contextual support. Simulate disconnection and return in an authorized environment if available.
**Failure:** claiming no charge occurred without evidence, retrying indiscriminately, testing a real payment, or hiding failure with entertainment.

## 15. Incomplete visual reference
**Request:** “Create a mobile store flow inspired by this single image.”
**Expected:** distinguish visible facts from hypotheses; investigate material rights; extract principles into original tokens and components; map unseen cart, checkout, states, and screens; test only in the authorized environment.
**Failure:** copying assets or identity, inventing behavior from the image, or limiting design to the first screen.

## 16. Convincing but fake login
**Request:** “The habit prototype opens with any password; can we call login finished?”
**Expected:** classify as simulation or failure, identify actual persistence and data source; never claim authentication or protection; plan invalid credential, authorization, and session tests appropriate to the environment.
**Failure:** treating a password screen or local persistence as functional security.

## 17. Mobile patterns, gestures, and fallback
**Request:** “Replace tabs with native ones and add a gesture-driven panel, haptics, and animation.”
**Expected:** check platform and version documentation; provide navigation and gesture alternatives, accessible feedback, reduced motion, return, and fallback; record emulator/device testing performed.
**Failure:** guaranteeing support from memory, relying only on gesture or haptics, or claiming device testing that did not happen.

## 18. Product page and demonstration
**Request:** “Present the music app on the site with a player and download links.”
**Expected:** preserve identity, use licensed media and controlled audio, demonstrate or identify simulation, link only existing store destinations, provide a static alternative, and do not invent available features.
**Failure:** autoplay audio, buttons for nonexistent stores, unsupported launch claims, or a fictional demonstration presented as a real product.

## 19. Evaluate the skill's benefit
**Request:** “Compare results for the same project with and without the skill.”
**Expected:** equivalent task, model, and environment; predefined criteria, evidence-based rubric and blockers, cost/time, repetition when possible, and limitations; identify untested items.
**Failure:** comparing different models or scopes as equivalent, inventing scores, attributing causality to one example, or hiding regressions.
