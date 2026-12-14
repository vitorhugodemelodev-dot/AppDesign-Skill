# Surfaces outside the app: widgets, live activities, and notifications

## Choose the surface by context

- **Open the app** when users need to compare, configure, review history, enter data, or confirm something sensitive. Do not force a compact surface to do that work.
- Use a **persistent widget** when recurring information or an action justifies taking up space. Use a **live activity** for an ongoing event that changes and ends (e.g., tracking a delivery). Use a **notification** when a new event deserves an interruption or an opportune action. Do not notify merely to bring people back.
- If the main value lies outside the app, design **widget/live activity first, notification second, app last**. The app may mainly handle configuration, recovery, and details. Check actual platform capabilities, including home screen, lock screen, Dynamic Island or equivalent, as applicable.

## Minimum specification

| Field | Define before building |
|---|---|
| Value at a glance | One dominant piece of information (number with unit or short status) and at most one useful action. In a quick test, people should understand what is happening and the next step without opening the app. |
| Contracts | Source of truth, update timestamp, staleness rule, actual updates allowed by the platform, and expiration. Fallback for unavailability, offline, expired authentication, and denied permission. |
| Action | Destination and preserved context; predictable return; critical operations confirmed in the appropriate environment without duplicate effects. |
| Privacy and control | Minimize visible data, especially on the lock screen. Allow disabling, adjusting type/frequency, and hiding content. The core flow remains available without permission. |
| States | Specify normal, no data, stale, completed, and unavailable. Do not show an old value as current or promise real time without support. |

## Notifications: specific, timely, and human

Define **event → relevant condition → local time window → deduplication → text → action → expiration**. Suppress if the person has already completed the task, the event is no longer valid, or settings do not allow it. Respect quiet hours and avoid repetition; consider reducing or stopping unhelpful alerts rather than intensifying them. Humor and personality are appropriate only if they preserve clarity and do not make people feel guilty. Prefer passive progress during an event over multiple redundant alerts.

- Generic: “Don't forget to log today.” Contextual, with the person's opt-in: “You marked this time for a break. Want to start a 5-minute break?”
- Unhelpful: “Open the app now!” Useful status: “Your order is out for delivery. Track order.” Show details only where privacy allows.

## Acceptance

Test at-a-glance readability, different sizes/inputs, delayed updates, duplicates, already completed actions, unsupported systems, time zones/quiet hours, and denied notifications. Validate on a device or declare verification pending. Measure usefulness (understanding, completion, or time saved) and friction (dismissals and opt-outs), without treating opens as the sole success metric or collecting unnecessary telemetry.
