# Research synthesis

## Phase I
G14-A: 540 episodes, 17 case9 and 13 case39 reserved families, 3 seeds and 6 arms; four predeclared primaries with Holm correction. Median family-mean cost difference vs greedy: case9 beam -4.549 and S1 -4.202 (adjusted p=0.0078 each; practical threshold not met); case39 beam -21.671 and S1 -18.183 (adjusted p=0.0159 each; practical threshold met). All met the historical +0.25 MWh shortfall safety noninferiority margin. Frozen historical evidence only, not confirmation against the corrected strong solver. Source: Phase I exec_v1/preregistration/G14A/G14A_DECISION_REPORT.md.

## Phase II
Development case9 median family-mean costs: ACOPF 10.68, multi-period OPF 11.06, beam 16.09, S1 17.98, greedy 36.22. case39: beam 155.61, S1 156.94, ACOPF 165.37, greedy 178.51. case39 OPF failure rate 5.6%; some multi-step arms use reduced cohorts. Source: PROGRESS_LEDGER_PHASE2.md and original F04 records. Phase III reconciled incomplete F04 work.

## Phase III
IEEE 118/300 platforms established. case118 ACOPF pilot 391 vs greedy 425, four families; case300 solver compute-blocked (>240 s). case9 matched architecture comparison TCN 17.08, CNN-LSTM 17.97, GRU 18.33, MLP 21.45; no compelling case39 winner. Budget-four arbitration OPF-first 12.53, confidence 14.71, always-S1 23.07, learned gate 27.05. Phase III physics loss was identically zero, so not a genuine PINN; conventional FNR denominator is FN+TP. Regional rules were not learned MARL. Source: PROGRESS_LEDGER_PHASE3.md and claims_phase3.csv.

## Phase IV
Sparse square-PF benchmark 288.5 s to 2.8 s (both iteration capped; not proof of feasibility). Actual verified per-step case300 OPF median 15–18 s. Fixed SVC row-broadcast and 100x unit defects. Preserve earlier evidence as-run; no silent numerical revision. case300_p4r1 feasible derivative distinct from original stress case. case118 corrected solver improves family means 12%; two case300 pilot families show reductions 40.4% and 84.6% vs greedy. All 27 case39 multistep episodes recorded complete.

Teacher data only 192 steps from 8 episodes; GNN collapses toward mean action. Some individual MLP/GRU point MAEs are below the 0.6312 mean-action baseline despite the broad negative verdict, but no robust closed-loop learning advantage is established. Differentiable AC residual gradient error 6.3e-4, voltage prediction MAE 0.0014 pu against plant; no closed-loop gain from physics loss. Residual RL diverges at original bound; disable for initial deployment. Value-of-computation gate 20.818 vs OPF-first 20.756 on 520 paired snapshots, latency price not identifiable because actions apply on same tick. MARL blocked; ANDES 1.10.1 Kundur engine regression passes, but 118/300 dynamics blocked by absent validated parameters.

Phase IV tournament (8 episodes, development): corrected OPF median cost 369.18, P95 9007 ms; CAPSM median 417.25, P95 96.3 ms; greedy median 425.42, P95 0.1 ms. CAPSM cost 13.02% higher than corrected OPF and 1.92% below greedy; descriptive latency ratio 93.53x, 7/8 wins vs greedy and 7/8 losses vs corrected OPF. Not deterministic timing or HIL evidence. No tier-A arm, G14-B closed. Source: Phase IV FINAL_VERDICT.md, claims_phase4.csv, raw tournament JSON.

## Thesis direction
Investigate actual closed-loop operational value of deadline-aware learning/optimization portfolios. Keep validated local controls and independent feasibility authority. Evaluate same plant, constraints, hardware resources, deadlines and information for each comparator; report negative outcomes. Do not infer utility compliance or IEEE standards compliance from benchmark case names. Full raw evidence is preserved in the separate master ZIP.