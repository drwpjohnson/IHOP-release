# Instructions for AI assistants (and people) working in this repository

This is the archived reproducer chain for Johnson et al. (2026, *Water Resources Research*): the IHOP
colloid-transport model, the scripts that produced every number in the paper, the compiled dataset, and the
methods records. It is **not a package**. Read this file before editing or running anything.

## The one rule

**Do not rewrite the fitting engine, and do not re-derive the model from the paper.** The engine is
`Code/unfav_master_fit.py` (class `Eng`, function `fit_col`). Its conventions are the product of documented
decisions, several of which reversed earlier choices for reasons that are not visible from the equations alone.
Adapting this code to new data means adapting its **data loader**, not its model.

## Before you change a file, and again after

```
cd Code
python3 unfav_master_fit.py --check
```

This refits three published columns (~30 s) and compares them with the archived master workbook. It must say
`CHECK PASSED` before you start and after you finish. If it fails after your edit, the engine or objective no
longer does what the paper says it does — stop and find out why. A rewrite that *runs* is the failure mode
this guards against; a crash is the easy case.

## Conventions you must not silently change

- **Retention profile = every colloid in the excised segment at the end of the run, attached AND in the pore
  water** (`rp = Y.sum(0)/ti` in `Eng.run`: states c + w + g + a). The excised sediment is extracted with its
  pore water, so the measurement counts mobile colloids too. Two earlier conventions are **retired** and must not
  be reintroduced: the attached-only profile `rp = Y[3]/ti` (v1.0 of this deposit; corrected in v1.1, see
  `Records/rp_mobile_inclusion.md`) and the injection-window *snapshot* of Johnson et al. 2018 eq. 4. Every
  engine asserts mass balance (injected = eluted + everything still in the column); if that assert fires, the
  RP or the effluent bookkeeping has been broken.
- **r_s is constrained within ×2 of its anchor** (v1.2; it was pinned in v1.0–v1.1): the favorable-condition fit
  for the same medium / size class / velocity (`FAVFIT` in `unfav_master_fit.py`), or 0.77 × Tufenkji–Elimelech
  where no favorable data exist (`"rs_anchor": "te"` in a setup file). The ×2 band is the accuracy of the anchor,
  not a free parameter. `--rs-band 1` restores the pinned r_s.
- **The v1.2 objective** adds four rules to the five weighted blocks: pointwise plateau with tolerance
  max(0.25, replicate SD), BTEC data at/below the detection limit scored at DL/2, BTEC weights ×2, and an RP-shape
  residual scaled by the segment's depth span (`Records/v12_fitting_update.md`). The WRR 2026 numbers come from
  v1.1 (tag `v1.1-wrr-revision`, Zenodo 10.5281/zenodo.25168105); this version does not reproduce them.
- **The objective** (five weighted blocks, `W_RP, W_SHAPE, W_PLAT, W_TAIL, W_TSLOPE`), the plateau tolerance,
  the −6 log₁₀ BTEC floor, the `IS ≤ 1 mM` exclusion (Li & Tong only; `drop_IS_le` in a setup), and the **branch-aware RP-shape window** (`rp_branch`,
  `condition_branch`, `NIN_PEAKED`) are method choices with their reasons in `Records/`. Change them only
  deliberately, and write down why.
- **v_ns = 0.05·v** is pinned. IHOP has **four fitted parameters**: α_s, α_m, f_x and **k_r** (plus r_s within its ×2 accuracy, v1.2). k_r is necessary
  in glass beads and nearly dispensable in quartz sand (Table SI-6); a per-column k_r on its 1e-9 /s lower bound
  means "effectively zero", not a measured value (`Records/kr_trend_analysis.md`).

## Fitting other data

1. Write the data into the tidy-CSV format of `Data/LiTong_experimental_data_tidy.csv` (columns documented in
   `Records/data_inventory.md`), **under a new filename**.
2. Run `python3 unfav_master_fit.py --csv yourfile.csv --allow-small-csv --out yourmaster.xlsx`.
   The `--allow-small-csv` flag relaxes a guard that exists to protect this project's shared master file;
   the message it prints explains why. If your retention profiles are not 10 points at 2 cm, `--nin-peaked`
   (the inlet points scored on a peaked profile) must be re-derived for your grid — see `sl()`.
3. If your columns need a loader change (different metadata, different C₀ handling), make it in the CSV-reading
   block of `unfav_master_fit.py`, run `--check` to confirm the published columns still reproduce, and record
   what you changed and why in your own notes.

## Where the reasons live

`Records/` holds the methods and decision records the paper cites. `MANIFEST.md` lists what this deposit
withholds (exploratory variants, the working notebook) and why. If a comment in a script points at a file
that is not here, that is the reason.
