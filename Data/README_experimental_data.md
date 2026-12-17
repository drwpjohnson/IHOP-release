# Li & Tong experimental data — see the canonical description

**The single canonical description of this data now lives in `Records/data_inventory.md`** (section "Data files — the single canonical record", plus §4 layout, §4b cleaning rules, and the C₀ row map). This file is a pointer so the description is not maintained in two places.

## Files here

- `DataFromLi&Tong.xlsx` — the original multi-tab workbook (**source of record**).
- `LiTong_experimental_data_tidy.csv` — plain-text long-format snapshot of exactly what the model uses.
- `extract_tidy_data.py` — regenerates the CSV deterministically from the workbook (reuses the reproducers' loaders).

## Regenerate

```
python extract_tidy_data.py     # with DataFromLi&Tong.xlsx present -> rewrites LiTong_experimental_data_tidy.csv
```

## The one thing to know before reading C₀ from the workbook

C₀ is at **row 14 for `Microspheres Glass Beads Li`** and **row 8 for the other three sheets**. Read the C₀ *cell*, not the header text. Full provenance (including the two Tong favorable columns with no C₀ in the sheet) is in `Records/data_inventory.md`.

## v1.2 additions (2026-12-17): other data sets fit with the v1.2 routine

Same tidy format as `LiTong_experimental_data_tidy.csv`. Fit with `python3 unfav_master_fit.py --setup setups/<name>.json --out <name>_master.xlsx` from `Code/`; each setup file holds that data set's data-input constants (injection length, porosity, grain size, fluid, detection limit, run length).

| file | data | setup |
|---|---|---|
| `CentralSands_avg_tidy.csv`, `CentralSands_avg_sd.csv` | Central Sands natural sediment (Rasmuson et al., EST 2019), 0.1, 1.0, 4.2 um, 2.5 m transport; A+B replicate means and their SD (used as the plateau tolerance) | `cs.json` |
| `Tong2005b_DA001_tidy.csv` | DA001 bacteria in quartz sand at 8 C (Tong, Camesano & Johnson, EST 2005b), 9 columns; read by `make_da001_tidy.py` from a project workbook (values rounded to 4-5 dp; the original files were not available) | `da001.json` |
| `JLA2007_5.7um_tidy.csv` | 5.7 um CML microspheres in glass beads (Johnson, Li & Assemi, AWR 2007), replicate means of log10 | `j57.json` |

Data caveats (Central Sands constants and recovery; DA001 rounding and TE size) are listed in `Records/v12_fitting_update.md`; the setups use the values in the project's data workbooks.

