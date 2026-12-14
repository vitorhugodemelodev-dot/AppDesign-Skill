# Research, genres, and visual direction

## Diagnosis: lack of a point of view

Gradients, emoji, cards, and whitespace are not flaws in themselves. An interface feels generic when these elements do not serve the same intent. Choose the desired first impression (for example: clarity, warmth, immersion) and perform a glance test: without prior explanation, does the hierarchy reveal the purpose and next step? Use observations, not a magic duration or revenue promise.

## Five-step research method

1. **Select comparables.** Define category, platform, market, audience, and task. If a reliable source of commercial relevance exists, use it for sampling, not as a quality measure. Record scope, date, and whether numbers are estimates. Without reliable data, use task relevance; do not invent rankings. Generally, 2–4 references are enough to start.
2. **Collect authentic screens.** Compare the same journey stage: entry, core action, empty, error, success, and external surfaces where accessible. Record source and platform. Distinguish direct testing, real screenshots, promotional showcases, and unobserved screens. Do not infer motion from a static image.
3. **Extract rules.** Classify the likely genre and note hierarchy, colors and their function, typeface family/roles, spacing, radii, icons, motion, voice, and states. Separate observation from interpretation.
4. **Find the gap.** Distinguish useful conventions from repetition without function. Compare shared patterns and seek opportunities tied to the task, not difference for its own sake. Write: “We observed X within this sample; if we change Y, we expect Z; we will test with W.”
5. **Create your language.** Add original color, voice, material, or character as appropriate; choose a signature tied to product value. Record it in `DESIGN.md` and read it before designing or implementing each screen. Turn each concrete decision into a rule, token, component, or acceptance criterion. Do not copy brands, recognizable layouts, text, or assets.

Observation record: **source/date/platform → screen/state → evidence → interpretation → keep, change, or test**. Without access, mark “unverified” and proceed with hypotheses; do not depend on a vendor or paid source.

## Five genres: start with the task, not the category

| Genre | Intent | Language rules | Differentiation | Test |
|---|---|---|---|---|
| **Quiet** | Solve quickly: tools, planning, finance, travel | Neutral background, one brand accent, typography leads hierarchy, prominent numbers and smaller but legible labels, functional space, little decoration | A signature moment at the task's high point, such as a clear daily schedule or live status | Is everyday use calm, and does the signature improve reading or action? |
| **Character** | Encourage return: learning, habits, companionship | Rounded shapes, distinctive colors, recognizable emotions, proportional celebration | Give it a function, story, and state that evolves with user action; do not use it as decoration | If removed, does the product lose something? Are controls and information still accessible without it? |
| **Atmosphere** | Change mood: focus, rest, mood | Full-screen imagery or 3D when useful, soft/dark color, slow motion, concise text, optional purposeful sound | An original material or object recurs in the UI, feedback, and identity without repetitive decoration | Does the feeling remain with sound off and reduced motion? |
| **Data** | Understand a situation and decide: health, training, or money metrics | One leading metric, semantic color with label, unit, and context; ring/gauge only when helpful, animated numbers without delaying reading | Explain in plain language what changed, why when known, and the next viable step | Can people interpret the metric and act without relying only on color or inappropriate recommendations? |
| **Loud** | Express and share taste: events, social, creation | Striking typography, user content as protagonist, selectable themes and effects, expressive voice | Personalization that creates something people want to use or share | Does the theme change while hierarchy, actions, contrast, and layout remain predictable? |

Define a dominant genre. Use a secondary one only on a surface or state with a defined function and coherent tokens. A primary metric does not eliminate useful tables; a quiet layout does not hide controls; an expressive voice does not obstruct recovery.

## From manual task to contextual action

Compare three models, not a mandatory progression: **tracking dashboard** (when history and analysis provide value); **character-guided ritual** (when recurring feedback turns a repetitive task into care); **ambient surface** (when a person needs an answer where and when the task happens). A combination may be appropriate if each surface has a clear role. See `surfaces-and-notifications.md` to specify and test the latter model.

## Minimum output

“For [audience] who need [task], the app uses [genre] because [reason]. It stands out through [signature] at [trigger], helping achieve [outcome].” Add three rules, three anti-examples, and one testable hypothesis each for the main flow and the signature.
