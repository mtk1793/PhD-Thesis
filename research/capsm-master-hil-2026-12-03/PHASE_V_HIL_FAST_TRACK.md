# Phase V: accelerated Simulink and CHIL

Freeze Phase IV. Develop Simulink plant and interface in parallel with essential Python improvements. Do not require a 300-bus EMT model to finish the initial demonstration.

1. MIL: source validated IEEE 9-bus or Kundur dynamic plant, then 39-bus. Verify initialization, event response, limits and device mapping. Keep 118/300 steady-state lanes separate.
2. Controller: corrected sparse OPF, fast feasible candidate, deterministic deadline routing, independent verification and prequalified fallback. Disable divergent residual RL. Keep local primary controls and protection in the plant.
3. Interface: measurement and action timestamps, sequence, topology version, validity, device IDs, units, P/Q references, SOC, measurement quality, expiry and fallback reason. Match actual model dimensions. Validate staleness, jitter and packet-loss behavior.
4. Actual delay: asynchronous solver and non-pausing plant. Reject late/stale results; hold prior action only if still valid, otherwise fallback. Measure end-to-end latency and simulator overruns. Choose deadlines from physical supervisory needs; 50–1000 ms sensitivity ladder only.
5. Teacher corpus: >=100 episodes x 24 valid steps, >=12 families, 3 feasible tiers; family-disjoint evaluation and label failed/fallback steps. Compare existing GNN/TCN and mean action; no unnecessary architecture search. Parallelize independent trajectories on available compute.
6. SIL/PIL: fixed-step execution, numerical and interface parity, timing and target compatibility. Verify dependencies rather than assuming arbitrary Python execution on real-time hardware.
7. CHIL: physical separate controller, real-time plant target, I/O calibration, watchdog, fail-safe, timing logs, repeatability. No CHIL claim until executed. HIL hardware/vendor and MATLAB release not specified; verify capabilities first. PHIL out of scope.
8. Equal-information/deadline comparators: corrected warm-started OPF/MPC, greedy, fast learned, OPF-first and CAPSM. Test nominal, renewable ramps, load changes, validated contingency and dynamic events, measurement loss, topology mismatch, timeout. Record cost, unserved energy, physical violations and recovery, actual timing and missed deadlines, fallback and curtailment.
9. Freeze and preregister before independent confirmation: family-disjoint data, justified margins, power analysis, strong eligible comparators, multiplicity correction. Report unfavorable results. G14-B remains closed pending gates.

No new .slx or physical hardware runs are delivered in this archive. The full local package contains detailed implementation and evidence navigation.