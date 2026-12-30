# ScienceForge v0.1 — active synthetic scientific discovery
A bounded dimensionless static response-law identification task. A hidden compliant-mechanism hypothesis is sampled uniformly from 24 models: 3 response families (linear, stiffening, saturating), four gain settings and two offsets. An experiment exposes a force, noisy integer response, and cost; the learner must infer the hypothesis and predict responses at three never-queryable force values. There are eight actions and a matched four-credit budget. Terminal reward equally weights exact identification and mean exact blind-bin forecast.

**Not a general scientific reasoning benchmark:** candidate grammar and noise are known; the laws are toy response curves, and force-unit calibration and model misspecification are not modeled. New laws, causal confounding, adversarial noise and genuinely unseen parameter regimes are future work.

## Entrypoints
- `./verify.sh` runs the initial unit tests, frozen heldout evaluation, independent tampering audit, and Lean trace proof compilation (Lean path can be set through LEAN).
- `python campaign.py train` fits two simple actual policy-gradient RL models before frozen evaluation. It refuses to overwrite the freeze. `python campaign.py evaluate` verifies model and code hashes before heldout.
- `python distill.py train/test` and `python finetune.py train/test` reproduce separate failed follow-ons; frozen models should not be overwritten.
- `python exact_policy.py` enumerates the exact finite-distribution expectation of frozen policies; `python crosscheck.py` independently recomputes exact expectation with a different pure-Python transition and reward implementation.
- `python replay_large.py` runs the frozen original policies on the predeclared two 16,384-episode fresh banks. Train/dev/test seeds are disjoint; in-distribution posterior states can recur across independent episodes.

All code requires Python 3.12 and NumPy. No torch, GPU, or PufferLib is used; environment has a small finite action space and a deterministic verifier, so a future PufferLib adapter can wrap the transition API with padded observations, explicit mask, and terminal decision action.

## A: true policy RL (no teacher)
REINFORCE learns coefficients over precomputed action features including one-step expected information gain and forecast gain, complexity/cost, and posterior concentration. It sees observed evidence-derived posterior and remaining budget only. Exact one-step likelihood is a known task assumption shared with adaptive strong baselines. The inference path uses a dot product and argmax. It does not call exact-ceiling recursion, policy teacher, hidden hypothesis, test seed, or heldout target responses.
Two independent optimization seeds (71,83) each train 3,000 episodes, using distinct initialization/sampling streams; checkpoints every 750 episodes selected by fixed 256-episode development bank. Code and weights hash-frozen before the first heldout.
 
| Policy | Exact expected matched-budget reward |
|---|---:|
| Information-gain greedy | 0.8189673611 |
| Forecast-gain greedy | 0.8118030093 |
| RL seed71 | 0.8233024691 |
| RL seed83 | 0.8278819444 |
| Full Bayes-optimal Bellman planner (ceiling) | 0.8341268519 |

The independent exact evaluator agrees on all four non-oracle fractions; the exact optimal result is 900857/1080000. Both frozen policy-gradient policies outperform the strongest greedy baseline on the complete specified finite distribution, by 0.004335 and 0.008915 respectively. Neither beats the exact planner. This is evidence only for this law grammar and noise/budget distribution.

Initial 512-episode bank means:
| Policy | Rep1 | Rep2 |
|---|---:|---:|
| Random | .674479 | .675130 |
| Fixed force6 cheap | .619466 | .601888 |
| Info greedy | .820638 | .801432 |
| Forecast greedy | .801758 | .788737 |
| RL71 | .824219 | .826172 |
| RL83 | .806966 | .793620 |
Initial empirical differences were statistically inconclusive; seed83 lost on both sampled banks. These are preserved, not erased. Exact expectation exhaustively sums actual noise probabilities and scores, whereas these estimates are subject to sampling variance.

## Failed follow-on
An amortized ridge fit to exact Bellman Q advantages, with polynomial interactions and two seeds, trained on 792 unique posterior states from a separate 3,000 episode bank. It underperformed on two fresh 4,096-episode banks. Reward-only REINFORCE residual fine-tuning (4,000 episodes per seed; different dev and two further disjoint 4,096 heldout banks) did not improve exact expectation over its distilled starting models. Neither follow-on is promoted. Receipts and frozen weights preserved.

## Proof and replay
Lean proves sound exclusion, positive weight iff both previous and likelihood weights positive, order invariance of weight update, and exact membership of the 24-element bounded candidate set. 32 actual sampled evidence traces check all 768 unnormalized posterior masses in the kernel; no sorry/admit. Exact replay uses independent pure-Python response formula, independently encoded deterministic noise and scoring; 6,144 initial traces accepted and 30,720 deliberate trace mutations rejected. This proves bounded discrete deduction and validates generated traces, not real-world scientific truth, arbitrary agent code, or cross-law generalization.

## Next gate
Add an out-of-grammar model family and hidden noise-regime inference, variable force calibration, and a separately frozen semantically shifted evaluation partition. Measure learned policy versus exact/adaptive strategies on uncertainty over model classes, not merely new random seeds. Extend Lean from exact finite inference to certified intervention outcomes and model falsification. For scalable RL, expose a state/action wrapper to PufferLib only after resource and dependency approval.

### Fresh larger frozen replication
Predeclared in `replay_large.py` before running: two seed banks, [1,000,000,1,016,384) and [1,100,000,1,116,384), 16,384 episodes each. No retraining after earlier heldout results. All 98,304 trace executions independently verified.
| Policy | Rep1 | Rep2 |
|---|---:|---:|
| Info greedy | .821350 | .817861 |
| RL71 | .823771 | .816610 |
| RL83 | .828512 | .825623 |
RL83 paired improvement .007161 (approx95% CI .001704–.012619) and .007762 (.002188–.013336). Seed71 differences inconclusive; one bank lost. Thus RL83 is the replicated empirical winner, while both frozen RL policies are mathematically better in expected reward for this bounded distribution.
