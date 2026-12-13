"""nokr_all_columns.py -- IHOP fits WITH vs WITHOUT the crawl->wall release k_r, for ALL 29 unfavorable
columns (canon_nokr_fit.py does the canonical five only). Added 2026-11-02 (W.P.J.: "Show me the fits with
versus without" k_r, after the all-colloid RP fix made k_r removal cost +23% on the canonical set).

Method: canon_nokr_fit.fit_variant, unchanged -- same residual vector as unfav_master_fit.fit_col, same
condition-level RP-shape window, nesting enforced by cross-seeding (no-k_r seeded from the +k_r optimum, then
+k_r re-seeded from the no-k_r optimum). The PLOTTED +k_r curve is the master-recipe fit, so the figure
matches UnfavorableMaster.xlsx.

Writes (in the current directory):
  nokr_all.json        overlay for ihop_plot_fits.py --columns ... --overlay nokr_all.json  (keyed by "Study.Col")
  nokr_all_costs.csv   per-column cost +k_r / no-k_r, excess %, RP and BTEC RMS both ways
Usage (from Code/):  python3 nokr_all_columns.py
"""
import sys, json, csv, collections
sys.argv = sys.argv[:1]
_src = open("canon_nokr_fit.py").read().split('if __name__ == "__main__":')[0]
exec(_src)

unfk = [k for k, m in meta.items() if m['chem'] == 'unfavorable' and not (m['IS'] is not None and m['IS'] <= 1.0)
        and len(cols[k]['BTEC']) >= 3 and len(cols[k]['RP']) >= 3]
grp = collections.defaultdict(list)
for k in unfk:
    m = meta[k]; grp[(k[0], m['medium'], m['size'], m['vel'], m['IS'])].append(k)
nin_of = {}
for key, ks in grp.items():
    br = condition_branch([rp_branch(cols[k]['RP'][:, 1]) for k in ks])
    for k in ks: nin_of[k] = NIN_PEAKED if br == 'peaked' else None

overlay, rows = {}, []
print(f"{'column':10s}{'cost +k_r':>11s}{'cost k_r=0':>12s}{'excess':>9s}{'RP RMS +/0':>14s}{'BTEC RMS +/0':>15s}")
for k in sorted(unfk, key=lambda z: (meta[z]['medium'], z[0], z[2])):
    nin = nin_of[k]
    wk = fit_variant(k, nin, True)
    nk = fit_variant(k, nin, False, extra_starts=[wk['p'][:3]])
    wk2 = fit_variant(k, nin, True, extra_starts=[wk['p'], nk['p'] + [np.log10(1e-9)]])
    ref = min(wk['cost'], wk2['cost'])
    tag = f"{k[0]}.{k[2]}"
    ex = 100 * (nk['cost'] - ref) / ref
    overlay[tag] = dict(bt=dict(x=nk['bt_fit'][:, 0].tolist(), y=nk['bt_fit'][:, 1].tolist()),
                        rp=dict(x=nk['rp_fit'][:, 0].tolist(), y=nk['rp_fit'][:, 1].tolist()))
    rows.append([tag, meta[k]['medium'], meta[k]['size'], meta[k]['vel'], meta[k]['IS'], round(wk['cost'], 3),
                 round(nk['cost'], 3), round(ex, 1), round(wk['rpRMS'], 3), round(nk['rpRMS'], 3),
                 round(wk['btRMS'], 3), round(nk['btRMS'], 3), f"{wk['kr']:.3g}"])
    print(f"{tag:10s}{wk['cost']:11.2f}{nk['cost']:12.2f}{ex:+8.1f}%  {wk['rpRMS']:.3f}/{nk['rpRMS']:.3f}"
          f"     {wk['btRMS']:.3f}/{nk['btRMS']:.3f}")
json.dump(overlay, open("nokr_all.json", "w"))
with open("nokr_all_costs.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["column", "medium", "size_um", "v_mday", "IS_mM", "cost_with_kr", "cost_kr0", "excess_pct",
                "RP_RMS_with", "RP_RMS_kr0", "BTEC_RMS_with", "BTEC_RMS_kr0", "k_r_fitted_per_s"])
    w.writerows(rows)
for med in ("glass", "quartz"):
    a = sum(r[5] for r in rows if r[1] == med); b = sum(r[6] for r in rows if r[1] == med)
    print(f"{med}: total +k_r {a:.1f}  k_r=0 {b:.1f}  ({100*(b-a)/a:+.1f}%)")
print("wrote nokr_all.json, nokr_all_costs.csv")
