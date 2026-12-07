# What Genesis improved, and how to measure its effect on AI agents
Retrospective case study, 7 December 2026

## Question and method
Which interventions improved an output against a recorded baseline? Which observations support a claim about the model producing it? We reviewed ten primary records across geometry, motion, rigging, game generation, SDK packaging, animal modeling and educational publishing/software. We recalculated the eel percentage and the median paired game-generation speedup from archived measurements. We did not rerun the historical experiments. Selection was purposive, and the records do not cover every project or chat. A benchmark row, a model run and a human judgment are different units of evidence. Pooling them into a project success rate would be misleading.

## Results
| Case | Observed result | Interpretation |
|---|---|---|
| R25 adaptive geometry [1,2] | With 2,048 faces in both meshes, shifting rings toward bends lowered the eel's sampled RMS correspondence error from 0.0018023 to 0.0014017 (22.2%). Five densities were tried per shape. | Better use of the same face budget on the selected specimen. Selection used the evaluation samples. There was no held-out animal, and artistic acceptance failed. Fox slices containing three contours expose a structural limit of single-ring sections. |
| RC32 walking [3] | At 30 Hz, measured drift fell from 0.63990 to 0.31994. The candidate was rejected. | A useful detector for deliberately injected slip on a rigid proxy. Halving drift did not establish natural lion movement or an acceptable animated game export. |
| RC41 contact [4] | In the 25-frame window centered at 15.05 seconds, contact correction reduced acceleration from 330.37 to 134.97 and jerk from 42,928.83 to 10,542.37 against baseline. At 14.2 seconds all three variants had identical acceleration and jerk. | Local measurements show where a fix acted. A selected window cannot establish whole-clip acceptance. |
| Game layout generation [5] | Across two tile libraries, three grid sizes and five seeds each, all 30 optimized outputs were recorded as identical to baseline. Median of the 30 paired runtime ratios was 49.7×. | Strong evidence for faster execution on these inputs. Road connectivity varied across seeds. Output identity alone cannot establish playability. |
| Turtle rigging [6] and Genesis SDK [7] | Exported idle/wave tracks passed 10 of 10 CPU checks. SDK smoke tests exercised installation and route discovery. | Export correctness and installability were tested. External game playback and independent agent performance require their own observations. |
| Elephant to zebra [8] | The guide transferred a concrete process: anchor landmarks to a reference profile, check width in front/rear views, build a clay silhouette and inspect it before adding stripes. The user preferred the elephant result and reported a difference between models. | This yields a repeatable modeling intervention and a human preference signal. No matched model runs or blinded ratings were available in the reviewed records. |
| Educational visuals [9] and Learning Studio [10] | Known rendering fixtures matched frozen outputs, and unsupported anatomy was rejected. Studio recorded 1,935 tutor/draft checks covering 405 lessons and 304 local seeds. Its provider was mocked. | Regression coverage and predictable failure handling are demonstrated. Student learning, academic accuracy of live model responses and real-provider performance remain open. |

## Implications for the engine
Store each reusable lesson with its starting failure, intervention, measured outcome, counterexample, acceptance decision and source. For triangle distribution, inspect branch topology before applying ring-density optimization. For locomotion, measure stance drift and review the complete rendered cycle in the target runtime. For generated lessons, retain deterministic answer checks and separately review the explanation a student sees. Include rejected trials in retrieval so an agent can recognize a previously failed shortcut.

## Proposed model comparison
Use a crossed design: Astra and Terra each receive the same unseen tasks with and without Genesis. A practical pilot uses four tasks (a branched animal, a quadruped walk, a seeded playable layout and a misconception-specific lesson), three independent runs per cell, 48 outputs total. Freeze references, user brief, tool access, retry policy and resource limits. Start each run in a fresh session and randomize order. Withhold test assets and acceptance keys from the skill. Save exact model/version, prompt, files read, tool calls, interventions, elapsed time, cost if available, errors and final artifacts. Count failed and incomplete runs.

Before generation, define task-specific technical gates and a visual or educational rubric. Have two reviewers score anonymized outputs independently. Record disagreement. Compare first-pass acceptance, final acceptance, revisions and observed failure types within each model and task. Report raw counts and paired changes; three repetitions and four tasks give an exploratory result. A stronger attribution requires replication on fresh tasks. The practical question is whether Genesis helps each model detect and repair a failure, and whether that benefit transfers beyond familiar examples.

## Source records

See the [evidence catalog](../evidence/README.md) for the ten original source records and their filenames.
