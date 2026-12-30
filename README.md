# ScienceForge v0.1 — standalone evaluation source snapshot

**Scope:** source-only portfolio evaluation release. No trained weights, raw blind traces, private orchestration or vendor implementation are included.

Source-level tests: python -m unittest -v test_scienceforge; lean Proof.lean / TraceCertificates.lean with compatible Lean. The test_no_oracle.py test requires withheld original models and cannot run in this snapshot. All models/frozen weights, raw JSONL traces, private runner and logs withheld. The original frozen benchmark and heldout predictions cannot be reproduced from this snapshot alone. Exact aggregate receipts include failed distillation/fine-tuning; both initial RL models beat greedy but neither beats exact Bayes planning. This is a finite toy static response-law benchmark, not general scientific discovery.

- [Historical original README](HISTORICAL_README.md) (byte-identical to the verified archive).
- [Release scope](RELEASE_SCOPE.md) and [smoke verification](CANDIDATE_TEST_RESULTS.md).
- [Exact archived-source manifest](ARCHIVE_SOURCE_SHA256.json) and [license scope](NOTICE.md).

Historical benchmark instructions may reference withheld artifacts. These are synthetic, bounded results, not production or external SOTA claims.
