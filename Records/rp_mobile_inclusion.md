# Retention profile must count the pore-water colloids — the mobile-colloid RP fix (2026-11-02)

**Status: IMPLEMENTED in code and re-run end to end (two rounds; §4b). 40 matching Manuscript/ files were then copied in on W.P.J.'s OK (§7 item 4); before that, — every regenerated deliverable is staged in `Claude outputs/RP_mobile_fix_2026-11-02/staged_Manuscript/`, mirroring the `Manuscript/` tree, for W.P.J. to review and copy (FILE PROTOCOL rule 11).**

## 1. The defect (found by W.P.J. and Noah)

The excised column sediment is extracted **with its pore water**, so the measured retention profile counts every colloid in the column at excision — attached or not. Since 2026-08-25 the model RP was `rp = Y[3]/ti`, the attached state `a` only. Colloids still in the mobile states at 10 PV — bulk `c`, graze `w`, and above all the crawl `g` — were left out. The crawl moves at v_ns = 0.05·v, i.e. only ~0.35 L during the 7 PV of elution, so a large part of it is still in the column, concentrated **downstream** of ~7 cm (it has left the upstream third).

The HYDEQ comparator had the same defect: `S_final = S1 + S2` omitted the mobile fast (`Cf`) and slow (`Cs`) regions.

## 2. The fix

`rp = (c + w + g + a)/ti` at 10 PV (IHOP); `rp = (Cf + Cs + S1 + S2)/ti` (HYDEQ). All states are carried on the same per-pore-fluid basis, so the sum is unit-consistent; the effluent keeps its v_ns/v weight on g because it is a flux, the RP is a stock. The solid-only profile is still returned as `rp_att` / `rp_solid` (HYDRUS's S — `hydrus_targets.py` uses it). **Every engine now asserts mass balance**: injected − eluted − Σ(all states) = 0 to 1e-8 of injected (it closes to ~1e-14; under the attached-only RP it missed by up to 6% of injected, Tong.U).

Changed (pre-fix copies in `Claude outputs/RP_mobile_fix_2026-11-02/code_backup_pre_fix/`): `unfav_master_fit.py`, `HYDEQ/hydeq_engine.py` (HYDEQ + `IhopReferenceEngine`), `weight_robustness.py`, `transfer_test.py`, `favorable_both_models.py` (moved from the eq-(4) snapshot to this convention — W.P.J.), `favorable_tail_clean.py`, `favorable_tail_SI.py`, `fav_convention_check.py`, `accum_refit_check.py`, `HYDEQ/hydrus_targets.py`, `HYDEQ/hydeq_verify.py` (new check C2), `check_consistency.py` (new CODE GUARD + new stale literals), FAVFIT in `unfav_master_fit.py`, `HYDEQ/hydeq_fit.py`, `weight_robustness.py`, `cft_rs_compare.py`. Exploratory probes and the legacy snapshot-era scripts carry a `STALE (2026-11-02)` header and were not re-run.

**Guards.** `check_consistency.py` CODE GUARD fails on any live script that assigns `rp` from `Y[3]` or `S_final` alone (sabotage-tested: re-inserting `rp=(Y[3,:]/ti)` in the master fails it). `hydeq_verify.py` C2: master and `IhopReferenceEngine` agree on the new RP to 0.00e+00.

## 3. Size of the defect at the ARCHIVED parameters (before any refit)

Mobile share of retained mass, and RP shift at 19 cm (log10), from `Claude outputs/RP_mobile_check_2026-11-02/`:

| | mobile share (max) | shift at 19 cm | shift at 1 and 5 cm |
|---|---|---|---|
| IHOP glass | 21% (Tong.O); AX/BU/U 8–9% | 0.13–0.35 dex | 0.000 everywhere |
| IHOP quartz | ≤3.9% (Tong.B) | ≤0.044 dex | 0.000 |
| HYDEQ 6, 7 (slow region) glass | 14–15% (Tong.O) | up to ~0.3 dex | — |
| HYDEQ 1, 2, 3, 5 | ≤1.2% | negligible | — |

At archived parameters glass RP RMS worsened (median 0.089 → 0.109; Tong.O 0.080 → 0.263, Tong.BE 0.062 → 0.178) while quartz did not move — hence the full refit (W.P.J., 2026-11-02, "update everything").

## 4. Re-run results — OLD (attached-only RP) → NEW (all colloids)

**Favorable r_s pins (FAVFIT):** gl 0.5/4 47.5→45.8 · gl 1.1/4 30.2→30.1 · gl 2/8 15.2→15.2 · gl 1.1/2 49.9→49.7 · gl 1.1/8 29.6→29.2 · qz 0.5/8 56.7→55.0 · qz 1.1/2 120.6→114.7 · qz 1.1/4 62.3→61.7 · qz 1.1/8 68.9→40.8 (*r_s not identifiable on Quartz Li I*, plateau_rs_decision.md §3b.1; no unfavorable column uses that pin). KR_MED pin in the favorable fits left as-is (standing decision not to iterate the r_s↔k_r loop).

**IHOP unfavorable master (29 columns):** quartz parameters move ≤0.03 dex except where its r_s pin moved; **glass α_m drops on many columns (Tong.CO −1.59, AE −0.98, AQ −0.78, CE −0.58 dex) and five glass columns now rail α_m at its 5e-4 lower bound (Tong.AE, AK, AQ, CE, CO); glass k_r swings ±2 dex and rails at 1e-6 on Tong.BN, CI, CO, CV (and quartz Li.M)**. Interpretation: under the old RP the fit needed multiple-interceptor *attachment* to put mass downstream; now the crawl colloids still in transit supply it. RP RMS (per column, `run_logs/master_param_shifts.txt`) improves on Tong.AE/AK/AQ/CE/E, worsens on Tong.O/U/AX; shelf+tail RMS worsens on several glass columns (the fit trades BTEC tail for RP).

| headline (artefact) | OLD (attached-only RP) | round 1 (superseded) | FINAL (round 2) |
|---|---|---|---|
| k_r constant glass (k_r_trend.xlsx) | 3.75e-5 /s | 2.00e-5 | → **1.26e-5 /s** |
| k_r constant quartz | 1.82e-5 /s | 1.97e-5 | → **8.91e-6 /s** |
| k_r glass/quartz ratio | 2.06× | 1.02× | → **1.41×** |
| k_r pin penalty glass / quartz | +4.8% / +0.9% | 22.4% / 2.5% | → **+47.4% / +3.6%** |
| k_r removal, canonical five (canon_nokr_stats.json) | +1.7% | 23.0% | → **+20.8%** |
| k_r removal, all 29 columns (nokr_all_costs.csv, new) | — | — | → **glass +61.1%, quartz +6.8%** |
| f_x size necessity (fx_trend.xlsx) | +32.2% | 66.1% | → **+60.3%** |
| f_x IS necessity | +17.5% | 13.8% | → **+13.8%** |
| f_x closure f_max / U* | 0.0060 / 0.99 kT | 0.0060 / 1.11 | → 0.0060 / **1.12 kT** (still a range) |
| fit-quality median, 19 conditions (table3_rows.json) | 12.49 | 14.74 | → **14.74** (half-split median 11.8 → 13.7) |
| IHOP RP RMS median / worst (29 columns) | 0.092 / 0.207 | 0.092 / 0.211 | → 0.092 / 0.211 |
| IHOP per-column total, full set (hydeq_fullset_stats.json) | 777.1 | 647.6 | → **635.2** |
| Hydeq7 per-column total | 609.0 | 637.1 | → **637.1** (HYDEQ unaffected by round 2) — IHOP and Hydeq7 now level |
| peak location within 1 cm (peaked columns) | 6/7 | 6/7 | → 6/7 |
| eq-15 branch, columns on the correct side | — | 28/29 | → 28/29 (miss Li.P) |
| replicate transfer RP RMS median (TransferTest.xlsx) | — | own 0.077 | → own 0.079, transferred 0.297, null 0.551 |
| weight robustness (WeightRobustness.xlsx) | all trends same sign | see round 1 | → α_s–IS (+), k_r–size (−) and f_x–|U_sec| (+) keep their sign in all 7 weight sets; k_r–velocity is +0.02 to +0.66 (significant only under shape_half and unitfix) |

**Identifiability (Table 4):** the free 6-parameter correlations changed materially even on quartz (e.g. glass 6 mM f_x/v_ns 0.99 → 0.57; aliasing f_x 9.1× → 1.5×), confirmed to be the fix and not drift: the pre-fix code reproduces the archived Table 4 (0.99/0.99/1.00…). The pinned 4-parameter block barely moves.

**hydeq_verify check D now FAILS on glass 6 mM** (eq (4) vs the all-colloid excision profile: tilt −0.067 > RP RMS 0.051). The 2026-08-24 claim that eq (4) is validated against what the column holds was made against the attached-only profile; against the full count it no longer holds on that column. Informational (eq (4) is retired), but the sentence in hydeq_engine's docstring "the published IHOP numbers do NOT require correction" is now history.

## 4b. Round 2 — widened bounds and one r_s↔k_r iteration (W.P.J., 2026-11-02: "1. Yes widen … 3. Iterate")

* **Bounds widened** in every IHOP fitter (`unfav_master_fit`, `kr_trend`, `fx_trend`, `canon_nokr_fit`, `identifiability_canon`, `weight_robustness`, `hydeq_fit` IHOP reference): α_m lower 10^-3.3 → **1e-6**, k_r lower 1e-6 → **1e-9 /s**. Result: α_m now sits at 1e-6 on **Tong.AE, AQ, CE, CO** — i.e. the fit sets near-surface attachment to effectively ZERO on those four glass columns; widening further cannot change that. k_r sits at 1e-9 on Tong.BN, CI, CO, CV and Li.M — k_r effectively zero there (their no-k_r excess is 0.0%). α_m and f_x are now written to the master to 4 significant figures (fixed 4-dp rounding would have stored 1e-6 as 0).
* **One iteration of the favorable k_r pin**: KR_MED 5.58e-5 / 1.87e-5 → round-1 clean constants **1.257e-5 / 8.909e-6 /s**; favorable refit moved FAVFIT gl0.5/4 45.8→45.3, gl1.1/4 30.1→30.0, qz1.1/2 114.7→111.5, qz1.1/8 40.8→40.7; unfavorable refit with those pins returned the SAME clean k_r constants (1.257e-5 / 8.909e-6) — the loop is converged at this precision.
* **With vs without k_r, all 29 columns** (`Code/nokr_all_columns.py`, new; figures in `Claude outputs/RP_mobile_fix_2026-11-02/with_vs_without_kr/`): removing k_r costs glass +61.1% and quartz +6.8%. Without k_r the glass BTEC drops to a lower, flatter shelf right after the PV-4 cliff (BTEC RMS e.g. Tong.BU 0.129→0.338, Tong.AE 0.197→0.389) while the RP barely changes — k_r is a BTEC-shelf parameter, as before, but under the corrected RP it is no longer dispensable on glass. On quartz only Tong.B (+151%), Li.S (+95%) and Li.V (+56%) need it materially.

## 4c. Hand-finished figure workbooks updated in place (2026-11-02, W.P.J.)

`Manuscript/Figures/` Figure1_HYDEQ, Figure4_IHOP_canon_mean_fit (Li-only canonical five; k_r removal there costs **+5.1%**, `Code/canon_nokr_stats_LiOnly.json`), Figure5_AlphaTrend, Figure6_FxClosure, SI-1a, SI-1b, SI-2, SI-4, SI-5, SI-6 now carry the final values; chart formatting untouched (method and tools: `Code/figure_update/README.md`; originals backed up). Axis minima extended where new values fell off scale: Figure 5 α_m to 5e-7 (Tong.CE α_m = 1e-6), SI-5/SI-6 k_r to 5e-10 (floor-hits at 1e-9). Not touched: Figure4_IHOP_canon_indiv_fits_not_used, SI-7 (HYDRUS check). Charts pasted into the Word files must be refreshed or re-pasted. Also fixed: `kr_trend.py` wrote k_r rounded to 8 decimals, which stored the 1e-9 floor-hits as 0 (now 4 significant figures).

**Table files renamed to the manuscript numbering (2026-11-03, W.P.J.):** `Manuscript/Tables/` Table-2-ParamsFullSet → Table-1-ParamsFullSet, Table-3-FitQuality → Table-2-FitQuality, Table-4-Identifiability → Table-3-Identifiability, Table-5-f_x-necessity → Table-4-f_x-necessity, Table-6-Hydeq-FitQual-FullSet → Table-5-Hydeq-FitQual-FullSet, Table-SI-4-ParamsFavorable → Table-SI-5-ParamsFavorable; stale in-sheet captions ("Table 7/8/9", "Table 2.") rewritten to the manuscript numbers, and SI-7 sheets renamed "Table SI-7a/b". Pre-rename copies: `Claude outputs/RP_mobile_fix_2026-11-02/manuscript_backup_pre_copy/Tables_before_rename/`.

## 5. A separate finding — the archived HYDEQ workbook was already stale

`Manuscript/HYDEQ/HydeqComparisonFullSet.xlsx` (archived) does **not** reproduce with the PRE-fix code on the current data: e.g. Hydeq1 on Li.M, archived cost 2.04, pre-fix code 8.64 (same as post-fix; Hydeq1 has no mobile pool). The archived **Table 6** totals, by contrast, are close to the new run for the unaffected structures (Hydeq1 18325 vs 18341). So old→new differences in the HYDEQ per-column parameters mix this fix with an older, unexplained drift; the IHOP master, by contrast, reproduces exactly with the pre-fix code (`--check` passed), so IHOP old→new is the fix plus the FAVFIT pin changes only.

## 6. What was produced, and where

* `Claude outputs/RP_mobile_fix_2026-11-02/staged_Manuscript/` — every regenerated file, at its `Manuscript/` path: FigsExcelsUnfav (master, k_r/f_x/α trends, fits_canonical, TransferTest, WeightRobustness, PNGs), FigsExcelsFavorable (Favorable_data_and_sim, CFT_rs_comparison, Figure4/SI5 workbooks and PNGs), HYDEQ (HydeqComparisonFullSet.xlsx + galleries, Figure6_IHOP.xlsx), Figures (Fig 7–10 workbooks under their **builder** names — the manuscript has since renumbered/renamed these, so they need mapping by hand; SI-3a–c, SI-8a–c PNGs), Tables (all nine, values refilled in place, formatting kept; every changed cell is listed in `run_logs/tables_cell_changes.log`).
* JSON artefacts written to `Code/`: `table3_rows.json`, `Table3_fit_quality_fullset.md`, `canon_nokr.json`, `canon_nokr_stats.json`, `identifiability_canon.json`, `HYDEQ/hydeq_full.json`, `HYDEQ/hydeq_canon.json`, `HYDEQ/hydeq_fullset_stats.json`, `artifacts/favorable_MI_table.json`. `check_consistency.py` now derives all headline numbers from these.

**NOT regenerated (no reproducer; hand-finalized native-chart workbooks):** `Figure1_HYDEQ.xlsx`, `Figure4_IHOP_canon_*.xlsx`, `Figure5_AlphaTrend.xlsx`, `Figure6_FxClosure.xlsx`, `FigureSI-1a/1b`, `SI-2`, `SI-4…SI-7` workbooks, `HYDRUSHydeqComparisonCanonical.xlsx` (HYDRUS side cannot be re-run here), `HydeqComparisonFullSet.docx`, the manuscript/SI `.docx` text. Their data now live in the staged source workbooks above.

## 7. Open items for W.P.J.

1. ~~Widen α_m / k_r bounds~~ — DONE (§4b); α_m still sits at the new 1e-6 floor on four glass columns, i.e. zero near-surface attachment there. That is now a result, not a bound artefact.
2. The k_r text and Figures 9–10: the glass/quartz contrast is 2.06× → 1.41× and k_r is now necessary on glass (+61% over 29 columns when removed).
3. ~~Iterate the favorable KR_MED pin~~ — DONE, converged in one step (§4b).
4. ~~Copy staged files~~ — DONE 2026-11-02 on W.P.J.'s OK: the 40 staged files whose names match `Manuscript/` exactly were copied in (originals backed up to `Claude outputs/RP_mobile_fix_2026-11-02/manuscript_backup_pre_copy/`). `unfav_master_fit.py --check` now passes against the new master. Left staged for W.P.J.: the Figure 7–10 builder workbooks, Figure6_IHOP.xlsx, Figure4_Favorable/FigureSI5_Favorable.xlsx and the -b gallery PNGs (their manuscript counterparts were renamed/hand-finished).
5. Manuscript text: S(x) definition, every number in §4's table.

## 8. SI-6 floor hit dropped (2026-11-03, W.P.J. option 1)

Tong.BN (glass 0.2 µm, 20 mM, 8 m/day) fitted k_r = 1e-9 (lower bound, effectively zero). It is removed from Figure SI-6 (Data!A5:C5 blanked, series range A2:B4); the 8 m/day geomean for that group is now the BE/BH geomean 9.19e-5 /s (was 2.04e-6 with BN included); k_r axis min and x-axis crossesAt restored to 5e-6. Reference lines (1.257e-5 glass, 8.909e-6 quartz) are the clean geomeans and were unaffected; no other SI-6 group contains a floor hit. Caption line added: "Tong BN (glass, 0.2 µm, 8 m/day) is not shown; its fitted kr fell to the lower bound (effectively zero)." Backup: `Claude outputs/RP_mobile_fix_2026-11-02/manuscript_backup_pre_copy/FigureSI-6_KrVsVelocity_pre_dropBN_2026-11-03.xlsx`.
SI-5 keeps its floor-hit points (Tong.BN, CI, CO, Li.M): W.P.J. 2026-11-03, they show k_r falling to ~0 at 2 µm and do not hide a trend.

## 9. Deposit v1.1 — staged, NOT published (2026-11-03)

Built for publication with the WRR revision (W.P.J.: Zenodo/GitHub updated at the revision request, not before).
Location: `Claude outputs/v1.1_release_prep/release_v1.1/` — `build_release.py` output plus the root files from the
IHOP-release repo (README.md, CLAUDE.md, LICENSE, requirements.txt, .gitignore, .gitattributes) and a new CHANGELOG.md.
- Code calls come from a STAGED inventory, `Claude outputs/v1.1_release_prep/CodeInventory_v1.1.xlsx` (new
  `build_release.py --inventory` option): six STALE eq-(4) scripts withheld, `nokr_all_columns.py` added → 39 scripts.
  *(Done 2026-11-03, W.P.J. approved: the staged inventory was copied into Manuscript/SI-spreadsheets/CodeInventory.xlsx; a plain `build_release.py` now gives the same 39/13 split — `--inventory` is no longer needed.)*
- Records: `rp_mobile_inclusion.md` added to RELEASE_MANIFEST INCLUDE (13 records); `kr_trend_analysis.md` and
  `fx_trend_analysis.md` carry a CURRENT 2026-11-03 block (four-parameter model, k_r size/velocity trends, f_x numbers).
- `kr_trend.py` floor-hit labels are now computed (they were hard-coded to the 08-24 set "U" and "M"); the STAGED
  `k_r_trend.xlsx` notes were patched to match. *(Done 2026-11-03: Manuscript/FigsExcelsUnfav/k_r_trend.xlsx patched the same way, byte-identical to the staged copy.)*
- README.md / CLAUDE.md updated: all-colloid RP convention, four parameters, real title, figure-builder → manuscript
  numbering, v1.1 tag naming. In the staged tree `unfav_master_fit.py --check` PASSES and check_consistency finds no
  stale value (8 JSON-derived claims unchecked, as documented in the README).
- At the revision: rebuild if anything in Code/Records changed (`build_release.py --inventory … --out <new dir>`; it
  cannot rmtree inside Box), copy the root files + CHANGELOG back in, add the article DOI, commit to IHOP-release,
  tag `v1.1-wrr-revision`, upload the zip to Zenodo as a NEW VERSION of 10.5281/zenodo.22715530.
- **Not in v1.1:** the point-wise plateau / plateau-and-tail overshoot penalty near the QL. It arose in Noah's
  natural-sediment fitting (another chat) and belongs with that manuscript (W.P.J., 2026-11-03).
- *(2026-12-06)* Curated Figures/ and Tables/ now live only in `FilesActive/PUBS/WRRJohnsonetal2026-IHOP/` (CLAUDE.md FILE PROTOCOL rule 13). `build_release.py` reads them from there, so connect that folder before the revision-day rebuild. A dry run on 2026-12-06 gave the same 106-file plan as the staged v1.1, and every curated file was byte-identical to the staged copy.
- *(2026-12-13)* **Rebuilt after review** into `Claude outputs/v1.1_release_prep/release_v1.1_2026-12-13/` (109 files; 39 scripts, 13 records) because Code (build_figure7–10, build_release) , Records and the PUBS SI figures/Table 3 changed after 2026-11-03. Root files and CHANGELOG copied in; CHANGELOG gained the SI-figure note. `--check` passes. Publish THIS directory, not `release_v1.1/`. Publish on Zenodo before submitting the revision.
- *(2026-12-13, later)* Rebuilt once more into `release_v1.1_2026-12-13b/` (107 files) with FigureSI-16a/b excluded (unused; kept in PUBS). **Publish `release_v1.1_2026-12-13b/`.**
- *(2026-12-13, final)* Built `release_v1.1_2026-12-13c/` (also excludes `*_not_used*`), synced into IHOP-release, committed (5c6c9f7) and tagged `v1.1-wrr-revision` locally; zip `IHOP-release-v1.1-wrr-revision.zip` made by `git archive` of the tag. Remaining: push (GitHub Desktop) and Zenodo new version.
- **PUBLISHED 2026-12-13.** Zenodo v1.1 = https://doi.org/10.5281/zenodo.25168105 (new version of concept 10.5281/zenodo.22715530; zip `IHOP-release-v1.1-wrr-revision.zip`). GitHub `v1.1-wrr-revision` tag pushed (commit 5c6c9f7). Description updated to the revised abstract + v1.1 note.
