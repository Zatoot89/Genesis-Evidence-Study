# QA V6.0 — conditional local prototype

| Test | Result |
|---|---|
| Existing baseline-compatible HTTP flows plus tutor and draft routes | PASS, 105 checks |
| Tutor and draft domain | PASS, 1,935 checks: all 405 lessons (three guidance steps and wrong-attempt adaptation), all 304 local seeds, mock provider validation |
| Mock provider HTTP route quota | PASS, daily quota persisted across restart |
| Adaptive domain | PASS, 12 concepts, 36 correct and incorrect paths, invalid/replay checks, isolation and withdrawal |
| Journey domain | PASS, dates, priorities, isolation, review intervals and goals |
| Chromium UI via in-memory request bridge to actual HTTP API | PASS, 10 listed scenarios, zero page errors |
| JavaScript syntax | PASS |
| Direct browser-to-localhost and audio playback | NOT TESTED |
| Live external model generation | NOT TESTED; no real API key used |
| Academic content approval, actual-device accessibility, school integration and security audit | DEFERRED |

The new local coach is rule-based, not an LLM conversation or validated diagnosis. It avoids returning raw answer fields, but no guarantee of all pedagogical hint quality is made. Generated drafts require academic review. Provider mock verifies request shape, metadata minimization, refusal/incomplete failure and rate cap; model output accuracy and billing are not verified. This is not production-ready; use synthetic records only. Tests and screenshot fixtures are synthetic. No PPS system, GitHub repository, or cloud deployment was changed. Previous release files remain on disk, not served by the active server. See v60/tests/QA_*.json and README_V60.md.
