# Independent validation

1. Establish unmodified IEEE 39-bus dynamic baseline and reproduce upstream reference traces.
2. Add wind/low-inertia and GFM/GFL benchmarks; compare identical disturbances and initial conditions.
3. Integrate CAPSM supervisory controller with bounded setpoints and fallback. Freeze baselines, seeds and test cases before evaluation.
4. Evaluate frequency nadir, RoCoF, voltage recovery, constraint violations, latency and deadline misses; report failures and uncertainty.
5. Progress from MIL to SIL to real-time execution to physical CHIL. Do not claim HIL without physical closed-loop evidence.
6. Use 57-bus real-time example and 118-bus scaling; FACTS, EV and 300-bus HIL remain acquisition gaps.
