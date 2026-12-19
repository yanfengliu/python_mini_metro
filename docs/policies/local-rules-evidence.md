# Evidence behind the local rules (python_mini_metro)

Incidents, measurements and experiment tables moved out of [local-rules.md](local-rules.md). Read only the section a rule links to.

## RL work

- **Agency test (`test_env_agency.py`):** six environment defects shared the same shape — each looked like a weak policy rather than a broken environment, and each was found by playing the environment rather than reading code.
- **Pre-job critic:** two lanes reviewing a residual design found, an hour into a four-hour pair of runs, that initialization did not match the design claim, so both runs were un-learning their own starting noise while printing a closing gap (20 minutes of review vs 4 GPU-hours).
- **Silently ignored knobs:** `--eval-episodes` was found by accident; auditing the rest of the surface with callee signatures open found 13 more ignored knobs, one invalidating the recorded learning rate of every warm start in the project's history. Positional-argument mismatches and post-`load()` attribute assignments are invisible if inspection stops at the caller.
- **Decision-problem shape and `EventGatedSemanticEnv`:** five sessions went to architectures while 99.8% of every rollout was a forced `WAIT` and 560 of 654 observation floats were permanently zero. `EventGatedSemanticEnv` was proved lossless for the scripted policy across 200 seeds (identical deliveries, decision counts and full action sequence) while cutting learner horizon by 135x.
- **Deferred throughput work:** measured ~1300 env-FPS from the environment pipeline against training's 133–235 FPS, with `SubprocVecEnv` 3.8x faster than in-process (refuting the IPC hypothesis). Throughput optimization was moot while reward stayed at 0.00 at every logged step.

## Game changes in service of the agent

- **Observation legibility:** a passenger rendered 0.5 px wide is destroyed before any network architecture sees it, making render scale, entity sizes and contrast co-equal levers alongside model changes.

## Long-running jobs

- **Early-stop telemetry:** the pointer-head RL run was stopped at 6.8M of 20M steps after an `n=40` checkpoint evaluation showed it below the blind control, saving eight hours of confirmed negative compute.
- **Outcome-predictive readout:** behaviour cloning reported 98.1% overall training agreement on a 99.8% forced-`WAIT` mixture while held-out real-decision agreement was 72.8% and the policy played like a network fed constant input; `scripts/bc_semantic.py --readout N` was added to report held-out real-decision agreement every N epochs.
- **Kill criteria and scheduled check-ins:** a 30M-step run burned a full night reproducing a result already visible at 6M; in other cases two training runs continued past convergence and a search run held 20 cores after partial output showed the effect collapsing.

## Adding an observation feature

Observations grew to 654 floats of which 590 were constant across an entire episode and only 45 were non-zero at any instant (~7% carrying signal) because additions were justified by plausible reasoning rather than paired delivery outcomes.

| feature | argument for it | what it bought |
| --- | --- | --- |
| per-end distances (`REACH`) | the teacher's rule needs them | agreement 44% -> 81.5%, score unchanged |
| rank of nearest unserved (`RANK`) | the network cannot do the argmin, so hand it over | agreement 73.8% -> 83.3%, score +2 |

Both features fired correctly (the rank block marked the teacher's graft target 5/5 times) yet neither moved delivery outcomes; across E40 and E41, agreement across 0–83% never predicted score.
