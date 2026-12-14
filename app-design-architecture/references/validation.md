# Validation and acceptance criteria

## Contextual checklist

- [ ] Problem, user, and main task are clear; assumptions are labeled.
- [ ] Dominant genre has a justification, original signature, and consistent application.
- [ ] Sources and comparable screens are cited if actually consulted; gaps are not invented.
- [ ] DESIGN.md or the existing system guides semantic colors, type, spacing, components, states, motion, and voice.
- [ ] Main flow reaches an outcome; each screen prioritizes one task without hiding context.
- [ ] Empty, loading, error, success, permission, offline, and extensive-data states are handled where applicable.
- [ ] Navigation, focus, keyboard, labels, contrast, and text alternatives are considered. Report tools and tests actually run; do not claim WCAG conformance without sufficient audit.
- [ ] Layout and content account for screen size, zoom, and reduced motion; distinguish design from actual verification.
- [ ] Buttons and links fulfill their promises or explicitly indicate unavailability; demos and fictional data are identified.
- [ ] Real-source data and errors are not fabricated. Contracts, authentication, privacy, and risk mitigation are appropriate.
- [ ] Available build, lint, automated and/or manual tests were run; results and blockers were recorded accurately.
- [ ] Visual review was performed only when authorized; if not, record it as pending.
- [ ] Delivery lists files, decisions, actual tests, limitations, and relevant next steps.

## Visual direction review

1. Show screen and brief context without explaining the design: can the person identify task, dominant information, and action? Record what they identified and what confused them; do not treat this as scientific measurement.
2. Compare two or more screens/states against DESIGN.md. Look for mixed icons, parallel scales, meaningless accents, and purposeless motion. Record file/component and justified exception.
3. Test the signature in the actual moment, not just the ideal screen. For example, compare whether a timeline helps find the next appointment with and without the highlighted element.
4. Test empty, error, and success in context. For external surfaces, check glanceability, privacy, stale state, and notification deduplication. If no implementation or device is available, mark the check pending.

## Quality during use and failure

1. Compare decision, interface, and real behavior: action acknowledged, progress, confirmed or unknown outcome, reversal when available, and clear exit. Record what is implemented, simulated, or absent.
2. Walk through the flow end to end, including re-entry and transitions between distant screens. Record navigation, label, or rule deviations with location, impact, and observed result, not just subjective impressions.
3. In an authorized test environment, exercise highest-risk states such as network loss during submission, partial results, empty lists, and unavailable responses after critical operations. Verify that permitted input survives, operations are not duplicated, feedback is accessible, and support appears at the right point. Without an environment, leave the scenario unexecuted.

## Prototype testing and learning

- For each relevant feature, compare the promise with behavior, data source, persistence, security, and evidence. Classify as verified within scope, implemented without verification, simulated, or unavailable. Acceptance of an incorrect password does not demonstrate authentication.
- Exercise a core journey, an alternate path, and risk-appropriate negative states; record environment, inputs, expected/observed result, and limitations. Check re-entry where persistence is promised. Do not make a real charge.
- When mobile or a product site is in scope, check platform capabilities, fallback, accessibility, brand consistency, and whether links and promises are real. Visual review and device testing require authorization and an environment; mark absence as pending.
- To compare with and without the skill, follow the controlled protocol and rubric in `mobile-prototypes-and-evaluation.md`: equivalent conditions, evidence, repetition when possible, costs, and limitations. Do not confuse a missing test with an observed failure or success.

## Audit

For each finding record: severity (critical/high/medium/low), exact location, reproducible observation, user impact, recommendation, and how to validate the fix. Do not invent occurrence counts. Prioritize blockers, security, data loss, and accessibility before hierarchy and visual refinement. Separate observed findings from hypotheses and state inspection scope.

## Example acceptance criteria

- Given no items, when opening the list, the user sees the reason and an action to create the first item.
- Given a network error during submission, entered data is preserved and the user can retry.
- Given keyboard navigation, the main flow is operable with visible focus and logical order.
- Given a request for reduced motion, nonessential animation is reduced or removed.
- Given unavailable real data, the interface explains unavailability instead of inventing values.
