# v1.2 fitting-routine update (2026-12-17, N.W. & W.P.J.; implemented by Claude)

**What and why.** N.W.'s fitting changes, developed to fit natural-sediment and other data (Central Sands, Rasmuson et al. 2019; DA001 bacteria, Tong et al. 2005b; 5.7 um CML, Johnson, Li & Assemi 2007) and checked on Li & Tong, were folded into `Code/unfav_master_fit.py` to make the routine robust. **No kinetic structure changed** (IHOP-B and IHOP-phi stay out; HYDEQ untouched). Handoff notes: `PUBS/WRRJohnsonetal2026-IHOP/Natural Seds/Handoff notes for IHOP chat/`; N.W.'s code and fits: `.../Natural Seds/Codes/`.

**Changes (unfav_master_fit.py only):**
1. Objective rules 1 (pointwise plateau, tol = max(0.25, replicate SD)), 2C (BTEC at/below the detection limit scored at DL/2; tail-slope target recomputed), 3 (BTEC weights x2), 4 (RP-shape residual x segment depth span).
2. r_s constrained within x2 of its anchor (favorable fit / favorable RP seed / 0.77 x TE). W.P.J.: x2 is the accuracy of a known parameter (e.g. the factor-two uncertainty in C0), not a fifth free parameter. **Supersedes the 2026-08 rejection of an r_s band (plateau_rs_decision.md s3).**
3. Multistart 3 seeds x 3 r_s starts (pin/1.5, pin, 1.5 pin), max_nfev 120.
4. `--setup setups/<name>.json` for data-input constants of other data sets (cs, da001, j57); tidy CSVs in `Data/` (DA001 built by `Data/make_da001_tidy.py` from N.W.'s workbook, values rounded 4-5 dp). `--rs-band 1` reproduces pinned r_s; `--eval-json` evaluates stored parameters.
5. Defaults: output and `--check` master are now `Manuscript/FigsExcelsUnfav/UnfavorableMaster_v1.2.xlsx`. **`UnfavorableMaster.xlsx` (v1.1, WRR 2026) is untouched** and still feeds the WRR-paper scripts. The WRR fits are reproduced by the v1.1 release (doi 10.5281/zenodo.25168105), not by this version. v1.1 script kept at `Code/_backups/unfav_master_fit_v1.1_2026-12-17.py`.
6. Non-detect tail points (BTEC_ND, at QL/2) are kept, as in v1.1 (W.P.J./N.W. 2026-12-17). N.W.'s copy of the Li & Tong CSV lacked them.

**Verification.**
- At N.W.'s stored parameters the new objective reproduces his costs on all four data sets to <=1e-13 (Li & Tong 309.824, Central Sands 130.167, DA001 188.538, 5.7 um 32.529) -- also proves the v1.1 engine = his allrp.py.
- Refits: 5.7 um 32.529 (identical); Central Sands 129.20 (vs 130.17); DA001 177.09 (vs 188.54; alpha_m had railed on N.W.'s older bound in 6/9 columns -- v1.1 widened bounds free it); Li & Tong 326.78 (vs 309.82) -- the difference is the BTEC_ND tail points on Tong.R (43.10 vs 24.84; 24.84 exactly when ND dropped) and Li.M; all other columns match to rounding (pins are the current FAVFIT, slightly different from N.W.'s older ones).
- `--check` (Li.R, Li.AE, Tong.R vs UnfavorableMaster_v1.2.xlsx): PASSED. Mass balance asserted every run.

**Effect on the Li & Tong fits (29 columns; `Claude outputs/v1.2_fitting_update/runs/comparison_LiTong_v11_vs_v12.txt`).** Mean |first RP point error| (log10): multiexponential (24) 0.108 (v1.1) -> 0.056 (v1.2); nonmonotonic (5) 0.149 -> 0.121. Mean RP RMS: 0.091 -> 0.054 and 0.125 -> 0.102. Ablation with the new objective but r_s pinned: 0.110 / 0.170 -- **the improvement comes from the x2 r_s latitude**, not from the objective rules. 12 of 29 columns end at a x2 bound; alpha_s shifts most in quartz (r_s*alpha_s trade-off). WRR Section 5.8 says IHOP cannot capture the first RP segment -- true of the v1.1 (pinned) fits, largely resolved in v1.2.

**Not done yet:** v1.2 release (CodeInventory/RELEASE_MANIFEST additions for setups/, Data CSVs, this record; CHANGELOG); downstream trend/table scripts still read the v1.1 master by design.

**Data caveats for the new data sets (from N.W.'s handoff, still open).**
- Central Sands: the setup uses porosity 0.32, v 4 m/day, grain diameter 195 um from the project data workbook; the paper (Rasmuson et al. 2019) gives 0.38, 3.4 m/day and 100 um. The 0.1 um recovery is 35.8% in the workbook vs 86.2% in the paper; no sediment blank; 1 um calibration unclear; ionic strength not recorded.
- DA001: values read from a rounded (4-5 dp) project workbook because the original files were not in the project; the TE pin uses d = 0.83 um (Tong 2005b cell size to be confirmed); the Apr-C1 outlet RP segment is open.
- 5.7 um: replicate means of log10; zeta potentials for f_x trends rest on interpolated end values (Johnson, Li & Assemi 2007).

