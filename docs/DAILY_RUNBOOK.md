# Daily publishing runbook — current contract

**Day 34 onward:** Follow [FLUENCY_CURRICULUM.md](FLUENCY_CURRICULUM.md) and course.config.json for the recurring 15-minute speaking cycle. Its timing supersedes older speaking instructions only; retain grammar, scenario rotation and all other requirements. Include the assigned technique and explicit timed AI/solo instructions in each new lesson and publication summary.


1. Compute today's day from 2026-10-29 in America/Sao_Paulo. Read only data/lesson-manifest.json first. If present, confirm individual record and public HTML; do not recreate.
2. If absent, choose earliest missing day, check incoming/day-NNN.json for pending submission. Never overwrite or skip pending days. Read COURSE_SPEC.md, GRAMMAR_CURRICULUM.md, course.config.json, data/grammar-roadmap.json and data/generation-index.json. Follow the day's grammar topic, review offsets, difficulty and scenario rotation. Preserve metaphor focus days and English-only content.
3. Generate exactly three genuinely new chunks and three verified reviews. Use incoming/day-028.json as schema example: lesson, new_chunks, foundation, focus_drill. Include primary grammar explanation, formula, examples, errors, contrasts and hidden exercises in foundation; integrate grammar into noticing, drills, speaking and writing. Review all cumulative cues for correctness. Use unique foundation key and chunk IDs. No private data.
4. Create only incoming/day-NNN.json on develop. GitHub Actions ingests, generates HTML and both indexes and individual record, validates all existing gates, commits atomically and deploys. Never hand-edit derived files during daily publication.
5. Confirm canonical manifest and public URL separately. Report queued versus published accurately; if blocked, give exact stage/error and do not claim success. Deliver English summary with six chunks, grammar focus, difficulty and link.
6. Preserve existing lessons and 90 minutes (20 foundations, 15 chunks, 30 substitutions, 15 speaking, 10 writing). No new automation, no extra homework, no invented mastery. Correct source errors without disabling validators.
