# CAPSM HIL source catalog

15 upstream repositories from the December 2 source kit. This is a reconstructed catalog, not the original ZIP or model binaries. No model has been compiled or independently HIL-validated. See manifest.json and individual source cards. License labels are preliminary; check upstream terms before use or redistribution. Run `python download_models.py` on a network-connected computer to acquire the MIT/GPL candidates locally. No third-party binaries are committed.

- [01 DESL-EPFL/IEEE-39-bus-power-system](https://github.com/DESL-EPFL/IEEE-39-bus-power-system) — OPAL-RT; Legacy R2015a SP1; model.zip; ARTEMIS
- [02 DESL-EPFL/IEEE-39-bus-4WG-power-system](https://github.com/DESL-EPFL/IEEE-39-bus-4WG-power-system) — OPAL-RT lineage; Four wind farms; model.zip; Initialization.pdf
- [03 Xiaoyang-Wang-TAMU/Unified_GFM_and_GFL_Testcases](https://github.com/Xiaoyang-Wang-TAMU/Unified_GFM_and_GFL_Testcases) — Simulink / PLECS RT Box; R2024a; IEEE39 GFM/GFL; separate PLECS HIL
- [04 PowerSystemsHIL/EPHCC](https://github.com/PowerSystemsHIL/EPHCC) — OPAL-RT; Legacy controller HIL; component libraries
- [05 mathworks/Simscape_Electrical_Support_Library](https://github.com/mathworks/Simscape_Electrical_Support_Library) — Speedgoat; R2025b+; 30/57/118 bus; 57-bus real-time example
- [06 Alec-Ben/Hardware-In-The-Loop-For-Grid-Resilience-Public](https://github.com/Alec-Ben/Hardware-In-The-Loop-For-Grid-Resilience-Public) — OPAL-RT / Arduino; SIL/CHIL; RT-LAB
- [07 JunZhang111/HIL_Microgrid_OPAL-RT](https://github.com/JunZhang111/HIL_Microgrid_OPAL-RT) — OPAL-RT; Documentation; model availability unconfirmed
- [08 StratakisStavros/grid-connected-pv-mppt](https://github.com/StratakisStavros/grid-connected-pv-mppt) — Typhoon HIL; PV MPPT; reported HIL experiments
- [09 imranmehdi5511/EMT-Microgrid-MATLAB](https://github.com/imranmehdi5511/EMT-Microgrid-MATLAB) — Simulink; Desktop EMT; real-time capability claimed
- [10 typhoon-hil/model-converter](https://github.com/typhoon-hil/model-converter) — Typhoon HIL; Converter, not benchmark
- [11 DESL-EPFL/Extension-of-the-IEEE-39-bus-Test-Networkfor-the-Study-of-Fundamental-Dynamicsof-Modern-Power-System](https://github.com/DESL-EPFL/Extension-of-the-IEEE-39-bus-Test-Networkfor-the-Study-of-Fundamental-Dynamicsof-Modern-Power-System) — Simulink; Low-inertia benchmark; HIL unconfirmed
- [12 Xiaoyang-Wang-TAMU/IEEE39BusSystemwithIBR](https://github.com/Xiaoyang-Wang-TAMU/IEEE39BusSystemwithIBR) — Simulink; R2024a; 4 GFM + 6 GFL; HIL unconfirmed
- [13 ALSETLab/pvmodel2020](https://github.com/ALSETLab/pvmodel2020) — OPAL-RT / Typhoon; PV models; retain license
- [14 jonlesage/EMT-Microgrid](https://github.com/jonlesage/EMT-Microgrid) — Simulink; Related to repository 09; desktop EMT
- [15 PowerSystemsHIL/HIL_2015_Symposium](https://github.com/PowerSystemsHIL/HIL_2015_Symposium) — OPAL-RT; Historical controller HIL; related to EPHCC