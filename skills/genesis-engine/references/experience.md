# Genesis evidence ledger

| Evidence | Finding | Appropriate reuse |
|---|---|---|
| Leonardo Q40 route-results.json | Thirteen recorded preset runs report verification, including lion PNG/GIF and tree PNG/GLB. | Select a tested export combination. The lion route records image animation; check any separate animated GLB on its own merits. |
| EduGenesis R75 RELEASE.md | 27 scene renders matched archived output, 9 lessons passed, 1,093 QA checks and 3 stress warnings. | Use known fixtures for regressions. Fresh setup, academic review and independent tests were pending at that release. |
| Native tree pilot, handoff.json and browser.json | A fresh agent used Q40 and V12.1. The generated 1000 × 1000 tree, source asset and embedded lesson image shared all 688,203 bytes. Chromium decoded it in the correct Grade 5 lesson. Swapping a valid cell PNG into its slot produced a provenance error. | Compare the specific consumer slot to the originating artifact, then introduce a plausible substitution. Retain the lesson's existing cell figure and distinguish a new observation prompt from source material. |
| Bilingual subtraction prototype | 231 integer pairs from 0 through 20 generated consistent outputs; 231 answer keys increased by one were detected. Unknown task and invalid subtraction requests were rejected. | Derive visual counts, worksheet and key from one exercise; independently recompute answers during verification. This was a JavaScript logic test. |
| Lion development | Facial proportions, silhouette, leg timing and perceived gait were separate editorial issues. The Q36R5 package contains walk.gif, a portrait and visual comparison, plus a separate reference-only GIF. | Use the generated walk for demonstrations. Compare with aligned views and isolate head changes from gait changes. Diagnose camera, contact and stride separately. |
| Independent model evaluation | P06 defines 3 briefs × 4 conditions × 3 repetitions, blind scoring and technical checks. | Run separately per model family. Cross-model benefit remains unmeasured. |

## Source packages

- Leonardo V3 Q40 (external source archive)
- EduGenesis V12.1 (external source archive)
- Native publishing pilot and evidence (external source archive)

For the tree pilot use Python 3.12 with NumPy, SciPy, Pillow, trimesh and numba. For optional browser verification use PyQt6-WebEngine and run scripts/check_published_tree.py against the exported practice.html and the original hero.png. Keep the original engine directories separate from outputs.

## Playable quadruped trial

Open assets/model/index.html for the character viewer and assets/runner/index.html for the fixed course. Both work offline. The new procedural lion and fox use rigid animated node hierarchies. Their Walk and Idle clips drive the same renderer. The archived Q36R5 lion supplies a separate sprite fallback. Its visual lineage and animation timing differ from the new GLB.

- Rendering. The viewer exercised two species, two clips and three frames each in Qt Chromium. Matched hashes between each GLB and its corresponding embedded copy established asset identity. The fox exercises a second morphology in the same generator; independent generalization to a novel brief remains open.
- Gameplay. Both rendering modes reached the finish after collision and restart, clearing 17 rocks over 30 seconds. Browser animation callbacks were near 16.7 ms in the test environment. The game updates model poses at 10 Hz; the sprite advances every 120 ms. Benchmark the target laptop separately.
- Fault injection. Both animals expose Walk and Idle. A clip-name-only check accepted the fox. The actual runner hashes the embedded bytes, detects a substituted fox, warns the player and displays the fallback. Run assets/runner/substitution_test.py with Qt WebEngine for the negative case.
- Gait. Run scripts/measure_stance.py assets/model/lion.glb --speed 1 with NumPy and SciPy. At a hypothetical 1 m/s, near-ground intervals showed 0.34–0.42 m cumulative horizontal travel per foot over one loop. This estimate uses an explicit 2 cm threshold and includes controller travel. Fit contact labels and inspect side-view motion before treating the gait as foot-locked. The runner uses screen-space movement and does not establish that physical speed.
- Rebuild. In a project copy, run python scripts/model_build.py then compare both files to the approved digests. Review an intended revision before updating the runtime's pinned lion digest. Run node assets/runner/test.cjs for deterministic collision/finish checks and python assets/runner/browser_test.py twice, with and without --sprite, to cover rendering modes.

## Accepted lion walk revision

The bundled lion now uses two-link inverse kinematics and a lower hip during Walk. At 1 m/s, the same 2 cm contact estimator measured hind paw travel falling from 34.1 to 14.1 cm and front paw travel from 42.0 to 6.3 cm per cycle. The 30-second Chromium runner completed all 17 obstacles with the revised model. Treat the earlier stance JSON as the baseline. Use lion-stance-revised.json to check regressions. The fox uses its original joint curves; transfer requires testing its proportions and stride separately.
