# CAPSM v2.7 — compact research reference and continuation

Date: 2026-11-30. This branch preserves the continuation reference without rewriting master. Original research v2.7 is an archival anchor, not the active best-performing controller. Continue from Devil God Phase II when available.

## Artifact registry

| Artifact | Location / integrity |
|---|---|
| Original research v2.7 | [Drive research archive](https://drive.google.com/file/d/1nKfunWG-wrR4oDrJ-lRAwDHplrE7-X-p/view) |
| Original thesis v2.7 | [Drive thesis archive](https://drive.google.com/file/d/11Ia5S8oY5oyv1DYg1X1Qvl-gbUuFOgW5/view) |
| Compact reference built in ChatGPT | CAPSM_V27_GOD_REFERENCE_UNDER_50MB.zip; 47,339,990 bytes; SHA-256 99c392e4fbbbd2e5ea9b59c28d8093452f3e267cf9f314e8ecc8be0f06a6e0d5 |
| Integrity | 656 entries, 655 manifest entries verified, ZIP CRC verified; 577 original files retained, 232 omitted. |
| Full AI directive | CAPSM_V27_GOD_PLAN.md, included in compact ZIP. |

**Binary upload status:** the ZIP is not committed by this registry commit. It is delivered separately in ChatGPT. Upload the exact verified archive into this directory when local authenticated git is available. Do not claim the binary is present on GitHub until verified. The original Drive permissions are unchanged.

Retained: original Phase10 300 AC tables, v26 sealed 75 AC tables, model checkpoints, source, unit tests, developmental results, canonical v26 CSV, reports, bibliography audit, original manifests. Excluded: redundant older v22/v23/v25 AC table caches, two large historical SQLite ledgers, pytest cache. Exact per-file SHA-256, inclusion state and recovery paths in SOURCE_SELECTION.csv inside the compact ZIP. Later evidence excerpts from Devil God Interim/Phase II and Python-first, plus the complete separate MCP v2.7 dynamic archive, are included. Excerpts are not standalone releases.

## Scientific reference

- v2.7 repaired cost/reward Bellman sign, terminal Q, legal successor mask, unique candidate sampling, paired sign-flip; 45/45 reported tests, 400 Q iterations, 75 developmental episodes / 1800 actions, 120 budget sweeps. Greedy 9979.72, corrected QI N32 10003.56, worse on all 15 exposed dev episodes. No new confirmatory result. Root v2.7 verdict matrix is inherited v2.6.
- Historical v2.6: QI N32 +94.09 vs greedy, retrospective sign-flip; myopic population N8 -646.2 exploratory, not confirmed. Keep all negative findings.
- Python-first sealed 27-family comparison: +0.0332284 worse, runner qualification mismatch needs repair before any new cohort. No reuse of exposed holdout.
- DG02 qualified physics on IEEE 9/14/39/118/300; 85 conditions; pandapower 300 tap conversion defect remains. Do not repeat full qualification unless contract changes.
- DG Phase II repaired four deliberation defects, trained 12 checkpoints, generalized QSTS 9/39 and family-disjoint gate. Integrated C2 41.9496 vs greedy 42.8149 on case9; 159.4741 vs 159.3824 on case39. Small developmental gain only on 9; original QI superiority unsupported. Safety 288 checks, zero interventions (clean data). No DG08/09/10/11 or confirmatory results.
- MCP v2.7 separate reduced-order dynamic package: preliminary frequency deviation improvements 20.4% load step and 15.4% generator outage; untrained S1, single runs, all deliberative, rotor angle degradation. Not independently qualified RMS/HIL.

## Continuation execution directive

1. Verify the compact archive, immutable historical SHA registry and dependencies. Recover complete Phase II workspace; keep original v2.7 and all previous releases unchanged. Minimal regression smoke only. Qualified single-owner runner must be used by every arm; causal state, once-only time advance and cost, immutable snapshots, explicit fallback, retain infeasibility and solver failures. Freeze runner hash.
2. Build physically credible family-disjoint stress regimes (renewable uncertainty, EV deadlines, coupled fleets, N-1, compound events, communication and observation disturbances). Preserve actual forecasts vs realization, common random numbers, resource constraints and per-network case contracts. Execute 9/39 then 14/118/300; do not fabricate benchmark mappings. Quantify classical-vs-oracle headroom.
3. Reuse qualified greedy, MPC and Phase II checkpoints. Improve bounded residual System 1 with hard-state curriculum/DAgger/offline constrained RL, compare architectures across multiple seeds. Evaluate closed-loop cost, safety and latency, not imitation alone. Repair System 2 with equal prior, distinct candidate and actual AC solve budgets, matched classical uniform/CEM/beam/MPC, terminal/ramp/deadline/fallback handling and exact reference. No quantum speed-up claim.
4. Measure oracle complementarity before training a learned gate; causal counterfactual action with same continuation vs complete policy rollout distinguished. Group split, calibrated uncertainty, rule and matched-rate random baselines; log every gate invocation. Recompute ambiguous oracle-gap percentage. Exact projection/PINN vs data-only under illegal proposals, shifted topology and corrupted observations; validate HOLD fallback. Zero violations on clean data not guarantee.
5. HMARL: centralized and regional baselines, 3->9->27->54->87 meaningful agents only where physically justified, actual trained distributed actions, resource conservation and communication accounting. Stop scaling if lower tier fails. Include robust resource scheduling and cyber resilience in synthetic simulator, not live grid.
6. Recover MCP dynamics and qualify independent SciPy/ANDES matched parameters; actual event traces, frequency, rotor angle, voltage and stability, numerical convergence. Do not fabricate parameters. Native PSS/E/Simulink/HIL external, explicitly unexecuted absent logs.
7. Integrated tournament: original-aligned CNN-LSTM+QI+gate+PINN+HMARL vs strongest hybrid residual+robust MPC+safe distributed control and strong classical alternatives. Matched budgets, common scenario families, one-factor ablations, cost/latency/safety Pareto. Preserve negative outcomes, bounded repair cycles, no indefinite tuning.
8. Fresh independent confirmatory families only after frozen architecture, runner, seeds, metrics, margins, power analysis and preregistration. Grouped paired inference, cluster bootstrap, justified sign-flip, Holm, all failures retained, clean rerun. Never reuse historical final cohorts or tune after opening.
9. Thesis: coherent narrative, not version log; evidence-only claims; DOCX/PDF, editable source, raw data, equations, figures, tables, ~200 verified references including justified foundational exceptions, reproducibility and claim ledger. Explicit unexecuted external validation, no padded pages. Separate execution status from scientific verdict.

The full 3,308-word plan delivered with the ZIP expands these requirements, deliverables and stop rules. Do not treat this registry as proof of experiment execution or binary upload.
