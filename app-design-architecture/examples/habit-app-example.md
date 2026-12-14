# Hypothetical example: habit app

This example is fictional: it does not represent real research, metrics, or tests.

## Brief
A person wants to maintain a small habit without feeling pressured. Platform: mobile. Flow: choose habit → see today's action → log → confirm. Access and identity decisions are still undefined.

## Direction
Primary genre **character** for frequent returns, with **quiet** elements in navigation and information. A small original garden changes when habits are logged; it communicates progress but does not threaten to die or guilt the person when they pause. Its function is legible feedback, without being necessary to operate accessible controls.

- Principles: clear action, kindness, understandable progress.
- Avoid: punitive streaks, intrusive notifications, color as the only indicator.
- Hypotheses to verify: the garden improves understanding of progress; guilt-free confirmation improves perceived control. Neither is a proven result.

## Screens and states
- Home: see next habit; primary action “Mark as done”; secondary “View habits”. Empty state offers to create a habit; loading indicates activity; error preserves action and allows safe retry; success offers undo.
- New habit: name, frequency, and confirmation with labels and validation; cancel returns without unexpected loss.
- History: data with dates and text; alternative to the visual garden.
- Signature: log → sprout gains a leaf → confirmation “Habit logged. Undo”. With reduced motion, the leaf appears without transition; text continues to communicate the result.
- Optional widget: “1 of 2 habits today” and “View next” action; if stale, “Open to refresh”. Do not show habit names on the lock screen by default. If the use case makes the widget the main surface, design it before the details screen.
- Notifications: only with explicit opt-in, at a chosen time. Example: “Your 5-minute break is scheduled for now. Start” if the person enabled this content and the action still makes sense. Suppress if the break has already been logged; allow opt-out in the app.

## Technical example, not prescription
Start with presentation, habit rules, and repository modules; choose local persistence or synchronization after learning the requirements. Define integrity and recovery before adding a backend. Test logging, undo, and errors; check keyboard/screen reader when an implementation exists. Tokens and colors are defined only after brand context and contrast validation.
