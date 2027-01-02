# Narrow Fluency Lab — independent supplementary curriculum

Direct URL (after the existing Pages deployment): https://alextgtome.github.io/complete-english/narrow-fluency-lab/

105 days, 5 consecutive 21-day cycles, 30 minutes/day (10+5+15), 52.5 hours total. Study at your own pace. All 105 lesson URLs are published together; there is no date-based gate or dependence on the main course. Use the same short source excerpt across the cycle. Website pages and progress are separate from the original 150-day program; the shared visual stylesheet is read-only.

## Curriculum and maintenance

- `curriculum.txt`: five cycles with 20 core expressions each, authentic sources and 21 distinct daily communicative objectives per cycle.
- `glosses.txt`: plain-English meanings, in vocabulary order.
- `build.py`: generates the independent manifest, lesson registry, vocabulary target/review matrix and static routes (all 105 individual pages). Run from any directory with Python 3.
- `registry.js`: independent curriculum and vocabulary registry; loaded by `lab.js`.
- `manifest.json`: independent numbered lesson URL registry.
- `lab.js`, `lab.css`: independent renderer, speech prompts, timing, local completion and evidence-based self-reporting.
- `validate.mjs`: static validation and render smoke test. Run `python3 narrow-fluency-lab/build.py && node narrow-fluency-lab/validate.mjs`.

The curriculum first introduces three expressions on each of cycle days 1–6, consolidates on day 7, and introduces the final two on day 8. Days 9–21 prioritize repeated retrieval; the algorithm gives every expression at least three target placements. The matrix lists exact +1/+3/+7/+14 opportunities that fall inside the cycle, in addition to actual target placements; these are planned, not learner achievements. Cycle 2 revisits transferable interview expressions during speaking. The three target cards require original oral production before revealing examples. No model answer is a script to memorize.

Sources were located by web search in January 2027; links are supplied directly. The plan provides creator-listed chapter boundaries when verified; otherwise it uses learner-selected short passages rather than claiming unverified video timestamps. Example sentences are original practice material and are not attributed to the source. YouGlish links are searches, not guarantees of a particular clip. Use the source's captions or transcript if available. Some sources may change over time; replace a broken link with a similar verified source and continue to reuse it, rather than widening the domain.

Completion and self-reported familiarity do not certify mastery. Keep recordings private on your device. Browser localStorage key: `narrow-fluency-lab:v1`. No server uploads or cross-device synchronization. Public, unlisted URLs are not private or access-controlled. No main-course files or deployment configuration need to change.

## Editorial checks

Keep the fixed 30-minute schedule, use only one primary speaking method per lesson, and allocate feedback and retry inside the speaking block. Benchmarks occur on cycle days 1, 7, 14 and 21 with the same question and optional local recording. Maintain English-only instruction. Do not invent learner evidence, achievements, source quotations, or performance ratings. This supplementary learning experiment is not a guaranteed path to C1.
