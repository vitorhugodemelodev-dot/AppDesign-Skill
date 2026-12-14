# UX, accessibility, and content

## From objective to screen

Map actor → trigger → intent → steps → outcome → recovery. For each screen record entry context, dominant objective, primary action, secondary actions, essential data, limits, exit, and return. Enable predictable navigation, undo where appropriate, and confirmation proportional to risk. Do not hide critical information in pursuit of minimalism.

## Required states, where applicable

- Initial and empty: explain the benefit and first step; distinguish a legitimate absence from failure.
- Loading: indicate progress honestly; preserve layout stability.
- Success: confirm the result and offer continuation or undo when useful.
- Error: say what happened, preserve input, and provide recovery; do not blame users or expose sensitive technical data.
- Partial/offline/permission denied: indicate limitations and possible alternatives.
- Extreme data: long text, translations, large numbers, increased scaling, and long lists.
- Controls: default, hover where available, visible focus, active, disabled, and error. Do not rely on color alone for meaning.

## Verifiable accessibility

- Use semantic HTML and native components when appropriate; structured headings, accessible names for controls, and an associated label for each field. Hide decorative icons from assistive technology.
- All important flows work with a keyboard: logical order, visible focus, no trap; dialogs manage focus and return. Announce important changes without spam.
- Typical WCAG 2.2 AA target: normal text contrast ≥ 4.5:1; large text ≥ 3:1; essential graphical objects and UI indicators ≥ 3:1 against adjacent colors. Evaluate exceptions and context against the standard; do not claim automatic conformance based on these ratios alone.
- Consider the WCAG 2.2 minimum target size of 24×24 CSS px or applicable exceptions; larger recommendations may help on touch devices. Check spacing, reflow, zoom, and orientation.
- Respect `prefers-reduced-motion`; allow persistent animation to be paused when necessary. Avoid flashes, autoplay audio, and exclusively animated indicators. Provide appropriate alternative text and captions for relevant media.
- Test with automated tools and manually with a keyboard and, when possible, a screen reader. Declare what was not tested. Source: https://www.w3.org/TR/WCAG22/.

## Mobile interaction

For tabs, gestures, panels, haptics, and motion, define purpose, accessible alternative, platform support, fallback, and evidence. A complex gesture must have a visible alternative; haptics cannot be the only signal. Check versions and limits in current official documentation, not a demonstration. Detail the matrix and tests in `mobile-prototypes-and-evaluation.md`.

## Responsiveness and content

Start with content and actual platform constraints. Use fluid layouts, readable sizes, safe areas, adapted navigation, and no overflow. Test small and large widths, zoom, and user preferences. Actions need clear, direct, human labels. Errors indicate the next step. Do not use guilt, artificial urgency, medical promises, or misleading persuasive language.

## Data design

Show unit, period, scale, source, and update time when relevant; explain unavailability and uncertainty. Color has consistent meaning with a legend and textual alternative. Avoid misleading charts, reference-free rings, or invented metrics. Health/financial advice should be cautious and context-appropriate.
