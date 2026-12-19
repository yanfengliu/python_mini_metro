# Local rules

Rules specific to this repo asked for by the owner; fleet canon lives in `../fleet/FLEET.md`, and gates already enforced by tests or linters are not restated here. Incidents, measurements and tables live in [local-rules-evidence.md](local-rules-evidence.md).

## RL work

[Evidence](local-rules-evidence.md#rl-work).

- **Gate env changes with `test_env_agency.py`:** any action-space, mask, observation or reward change is unfinished until `test_env_agency.py` passes, and new agency invariants belong in that test, not prose.
- **Log every RL experiment, including failures:** record hypothesis, measurement and blunt verdict (`CONFIRMED`, `REFUTED`, `INVALID`, `SUPERSEDED`) in `docs/rl-experiments.md`.
- **Report against `docs/rl-model-selection.md` or state shortfalls:** pre-registered protocol is 5 seeds per config, ≥20 held-out episodes, run-level stats and best-seed as diagnostic only; state any shortfall beside the number.
- **Keep shaping and curricula outside the task contract:** place training aids in training wrappers, never inside `RewardMode`, the action space, the observation or the render profile.
- **Run a design critic before multi-hour jobs:** review initialization and assumptions independently before committing GPU-hours, not mid-run.
- **One silently ignored knob means auditing the whole surface:** trace every flag, constructor keyword and constant from parse site into its consumer with the callee signature open, then try to refute suspects independently.
- **Measure the decision problem before tuning the learner:** probe decisions per episode, forced-action share and live observation fraction before iterating on architectures.
- **Use `EventGatedSemanticEnv` for semantic-lane RL:** it is lossless on scripted behavior (200 seeds) and cuts horizon 135x; state an explicit reason before querying every six ticks.
- **Evaluation is never assisted:** disallow shaping wrappers, privileged channels and teacher actions on held-out evaluations.
- **Defer throughput work until a policy earns reward:** do not restart env-throughput optimization while reward is 0.00.

## Game changes in service of the agent

[Evidence](local-rules-evidence.md#game-changes-in-service-of-the-agent).

- **Treat observation rendering as a design surface:** weigh render scale, entity size and contrast alongside network architecture rather than assuming the game is fixed.
- **Price game changes against model fixes:** render or mechanic edits rotate task fingerprints, invalidate saved policies and are locally high-risk under `AGENTS.md`; re-derive how much game change remains necessary after model-side fixes.

## Long-running jobs

[Evidence](local-rules-evidence.md#long-running-jobs).

- **Emit the decisive metric while the job runs:** print the outcome-predicting metric on a fixed interval with `flush=True` so losing runs can be stopped early.
- **Print predictive metrics, not convenient aggregates:** report held-out real-decision metrics (`scripts/bc_semantic.py --readout N`), never mixture agreement diluted by forced `WAIT`.
- **State the kill criterion before starting:** fix the stop condition before launching a long run rather than waiting to inspect the end.
- **Check in on a schedule, not on completion:** monitor active runs periodically so settled or collapsing jobs do not burn hours or cores.

## Adding an observation feature

[Evidence](local-rules-evidence.md#adding-an-observation-feature).

- **Name the falsifier before writing the feature:** state the measurement and sample size that would prove the feature useless (BC agreement alone is not a falsifier — 0–83% never predicted score).
- **Measure paired delivery outcomes at adequate `n`:** deliveries have ~1-rung per-episode noise on a ~5-rung ladder, so sub-45 delivery effects need `n` in the hundreds; report the minimum detectable effect beside the result.
- **Remove features that do not move outcomes, and prove removals neutral:** drop dead weight that dilutes the observation, and apply the same paired measurement before claiming a removal simplifies anything.
