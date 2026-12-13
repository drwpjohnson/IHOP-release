# Changelog

## v1.1 — WRR revision (staged 2026-11-03, rebuilt 2026-12-13 after review; to be published with the revised manuscript)

**Retention-profile correction (the reason for this version).** In v1.0 the modelled retention profile (RP)
counted only attached colloids (state a). The excised sediment was extracted *with its pore water*, so the
measured RP counts every colloid in the segment at excision. v1.1 counts all four states, c + w + g + a
(`rp = Y.sum(0)/ti`); the HYDEQ comparator likewise counts Cf + Cs + S1 + S2. The omission mattered mainly in
glass beads, where colloids still crawling (state g) at 10 PV sit downstream of ~7 cm. Every fit, figure and
table was regenerated. Full account, with old → new values: `Records/rp_mobile_inclusion.md`.

Consequences carried into the revised paper:
- IHOP is a **four-parameter** model (α_s, α_m, f_x, k_r). Removing k_r now raises fit cost by 61% in glass
  beads and 7% in quartz sand (`Code/nokr_all_columns.py`); pinning it to one per-medium value costs +47.4% /
  +3.6% (Table SI-6). k_r decreases with colloid size and rises with pore velocity (Figures SI-5, SI-6).
- Per-medium k_r (floor hits excluded): glass 1.26e-5 /s, quartz 8.9e-6 /s.
- f_x size necessity +60.3% (Table 4); f_x closure f_max 0.0060, U* ≈ 1.1 kT, n = 15 (Figure 6).
- IHOP total cost over the 29 columns 635.2 vs 637.1 for the seven-parameter HYDEQ structure (Table 5).

Other changes:
- Fit bounds widened: α_m lower bound 10^-3.3 → 1e-6; k_r lower bound 1e-6 → 1e-9 /s (several glass columns
  had railed). A k_r at 1e-9 is reported as "effectively zero".
- Favorable-chemistry fits moved to the same all-colloid RP convention; r_s anchors (`FAVFIT`) refreshed.
- Every engine asserts mass balance; `check_consistency.py` refuses any live script that builds the RP from the
  attached state alone.
- `unfav_master_fit.py --check` (golden-value test), `--csv`, `--allow-small-csv`, `--out`, `--nin-peaked`
  (added 2026-09-22, already on GitHub after v1.0). Root `CLAUDE.md` with rules for assistants and re-users.
- Tables renamed to the manuscript numbering (`Manuscript/Tables/Table-1-…` etc.).
- Withheld from v1.1 (still in v1.0): six early size-series scripts that used the retired eq-(4) snapshot RP
  (`fx_pin_test.py`, `gl_is_free_test.py`, `gl_is_fx.py`, `qz_is_fx.py`, `serial3_quartz_check.py`,
  `serial3_size_fit.py`). Added: `nokr_all_columns.py`, `Records/rp_mobile_inclusion.md`.

- SI figure files match the revised SI: Figures SI-10 and SI-12 show BTECs left and RPs right; Figure SI-13 is
  split into SI-13a–f. `build_figure7.py`–`build_figure10.py` now write to `Manuscript/FigsExcelsUnfav/figure_builders/`
  so they never overwrite the hand-finished workbooks in `Manuscript/Figures/`.

## v1.0 / v1.0.1 — WRR submission (2026-09-11)

Initial deposit. Zenodo https://doi.org/10.5281/zenodo.22715530; GitHub tag `v1.0.1-wrr-submission`.
