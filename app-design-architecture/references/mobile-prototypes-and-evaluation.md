# From concept to verifiable prototype

Use this guide for mobile apps, AI-assisted prototypes, and product pages; adapt rigor to the task. A demonstration is a source of hypotheses, not proof of model superiority, conversion improvement, or production readiness.

## 1. From visual reference to system

1. Record objective, audience, platform, main task, and requested scope. If an image or mascot is supplied, record its source, license, and permission; ask for an alternative when rights are uncertain. Do not copy third-party branding, distinctive composition, text, or assets.
2. Observe only what the image actually shows: hierarchy, composition, typography, colors, spacing, icons, shapes, imagery, and proportions. Separate interpretation from evidence; a static image does not prove flows, animation, responsiveness, or functionality.
3. Record gaps to resolve: navigation, long content, screen sizes, loading/error/empty states, accessibility, actions, and behavior. Describe hypotheses and confirm critical ones with tests when possible.
4. Translate selected principles into semantic tokens, reusable components, variants, and content rules in `DESIGN.md`; develop an original signature tied to the task. If there is a character, define its function, states, and an accessible alternative that does not rely solely on imagery.
5. Apply the system to the entire flow, not only the reference screen. Compare at least two screens and relevant states with the system; document deliberate deviations and how to validate them.

## 2. Purposeful mobile interaction

| Feature | Decision and verification |
|---|---|
| Navigation and tabs | Choose patterns familiar to the platform and task; preserve labels, orientation, back navigation, and safe areas. Use a native component only when available and appropriate; document an alternative. |
| Touch and gestures | Give perceptible feedback; offer a visible, accessible action equivalent to any complex gesture. Consider target size, scroll conflicts, cancellation, and panel dismissal. |
| Panels and dialogs | Define opening, closing, focus, exit without data loss, and content that fits small screens, virtual keyboards, and safe areas. |
| Haptics, audio, and animation | Associate effects with meaningful events, never as the sole signal. Respect reduced-motion preferences and system settings; audio only with appropriate user action/consent and pause control. Do not depend on haptics being available. |
| Compatibility | Consult current official library and platform documentation for minimum version, capabilities, and limitations; record source, version, date, and fallback. Do not infer compatibility or a visual effect from a demonstration. |

Distinguish code review, emulator, and real-device verification; record platform, version, conditions, outcome, and blockers. Do not claim haptics, screen readers, gestures, or performance were tested if they were not.

## 3. Feature reality matrix

For each relevant feature record **feature/action | purpose and user promise | interface | data and source | behavior/contract | persistence | security | test and evidence | status and outstanding work**. Possible states: **implemented and verified within the stated scope**, **implemented without verification**, **simulated**, **planned/unavailable**. Status describes evidence, not a production guarantee.

- Authentication: name provider and environment if present; test invalid credentials, session, sign-out, and server authorization where applicable. A screen accepting any password **is not authentication**. Do not store or expose credentials; visibly identify simulated mode in demos and do not claim real protection.
- Data and persistence: identify fixed or fictional data, storage scope, and close/reopen behavior. Local state surviving a restart does not prove synchronization or a real account.
- External operations: cart, purchase, payment, import, media, and store links must state what they actually do. Use only an authorized test environment for payments; without integration, do not perform real transactions or present fictitious success as real.
- Test relevant actions and negative states, not just happy-path clicks. Record environment, safe inputs, expected/observed behavior, and evidence; declare outstanding work when impossible. Disable or label unavailable commands and prevent fictional data from accidentally appearing real.

### Acceptance examples, according to scope

- **Commerce:** browse product → cart → checkout, change and remove items, handle empty states and consistent price/availability; declare where the simulation ends. For real operations, validate totals and stock on the server and handle uncertain payment outcomes.
- **Habits:** onboarding → create/select → mark/unmark → return; check promised persistence and day/time-zone changes where relevant; if login is real, invalid credentials must be rejected. Character and animation must not obscure state or access.
- **Music:** play/pause authorized media, favorite, and check stated state and persistence; timer explains completion and handles interruptions. Import, permissions, background audio, and unavailable media depend on scope and platform; do not claim they work without testing.

## 4. Product site and demonstration

When the site is in scope, share identity, tokens, and language with the app without confusing marketing with implementation. Show real benefits and flows; label interactive demos as simulated and avoid manipulating real data. Use only real, authorized store links; if not published, state unavailability instead of creating a misleading button. Do not claim features, prices, availability, or results that cannot be substantiated.

Audio, video, scroll effects, pointer motion, and 3D objects should improve understanding, not obstruct reading, focus, keyboard navigation, or touch. Offer a static alternative and reduced motion, without autoplay audio; verify performance and loading in an available environment. Games or 3D experiences belong only when requested or genuinely relevant, with their own scope and controls, without assuming a demonstrated animation is functional.

## 5. Learning and comparative evaluation

Use this protocol only when comparative evaluation is requested or justifies the cost; do not treat the scenarios below as executed.

1. Before generation, fix task, scope, platform, model and version, initial context, sources, dependencies, constraints, environment, time, and budget. Define criteria and weights before seeing results; record hypotheses and limitations.
2. Compare runs with and without the skill, with the same task and conditions, varying only skill availability. Document equivalent prompts, settings, tools, versions, seeds when available, and unavoidable changes; use isolated projects and authorized test data. Do not claim a confident causal effect if conditions differ.
3. Repeat across different tasks and, when feasible, multiple runs. Evaluators blind to condition identity can reduce bias; record who evaluated and conflicts. Do not conceal failed blinding.
4. Use a per-criterion rubric: **not applicable**, **not tested**, or **0 absent/failed, 1 partially demonstrated, 2 demonstrated with evidence**. Do not count untested items as failures or successes; report coverage. Criteria: core journey; identity and consistency; states and recovery; accessibility; real functionality versus simulation; architecture and maintainability; performance; clarity of delivery; time and cost. State what was measured, method, environment, and gaps. For time/cost record value and unit separately; do not confuse them with quality scores.
5. Cite a path, command, authorized screenshot, or test log for each score; hypotheses and static review are not functional or visual tests. Security errors, data loss, or false promises are blockers even with a high average. Compare findings and variability, not just a total; report sample limitations and proportionate conclusions.
6. Turn recurring failures into a skill-improvement hypothesis, new regression scenario, targeted change, and new evaluation. Also record regressions or added cost. Do not self-evaluate with invented data.
