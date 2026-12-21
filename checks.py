"""Consistency checks on Supplementary Table S3 that need no generator (except check 8, which
compares recipes). Reads table_S3.csv and figure_comparison.csv / figure_S2_points.csv
(written by make_overlays.py)."""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table_S3.csv", encoding="utf-8")))
post_abs = np.array([float(r["Post-Match |SMD|"]) for r in rows])
post = np.array([float(r["Post-Match SMD"]) for r in rows])
pre_abs = np.array([float(r["Pre-Match |SMD|"]) for r in rows])
pre = np.array([float(r["Pre-Match SMD"]) for r in rows])

print("1. Pre-Match SMD recomputed from the printed Mean±SD columns,")
print("   (mean_revasc - mean_norevasc) / sqrt((sd_revasc^2 + sd_norevasc^2) / 2):")
n_exact = n_close = 0
for r, p in zip(rows, pre):
    m1, s1 = map(float, r["Revasc Mean±SD"].split("±"))
    m2, s2 = map(float, r["No Revasc Mean±SD"].split("±"))
    d = (m1 - m2) / np.sqrt((s1 ** 2 + s2 ** 2) / 2)
    n_exact += round(d, 3) == p
    n_close += abs(d - p) <= 0.005
    if abs(d - p) > 0.005:
        print(f"   {r['Covariate']}: recomputed {d:.3f}, printed {p:.3f}")
print(f"   {n_exact} of 19 equal the printed Pre-Match SMD at 3 decimals; {n_close} of 19 within 0.005.")
print("   The Post-Match columns cannot be checked this way: the table prints no matched-cohort means or SDs.")

print("\n2. Post-Match |SMD| summaries:")
print(f"   mean of the 19 printed values = {post_abs.mean():.4f} "
      '(Table S3 caption and Results: "0.069")')
print(f"   minimum {post_abs.min():.3f}, maximum {post_abs.max():.3f} "
      '(Results: "range 0.001–0.142")')
print(f"   |SMD| < 0.1: {np.sum(post_abs < 0.1)} of 19; |SMD| > 0.1: {np.sum(post_abs > 0.1)} of 19 "
      '(Figure S2 caption: "15/19 (78.9%) achieve Austin criterion (|SMD|<0.1)")')
print(f"   all |SMD| < 0.15: {bool(np.all(post_abs < 0.15))}")
print(f"   |Post-Match SMD| equals Post-Match |SMD| in every row: {bool(np.all(np.abs(post) == post_abs))}")

print("\n3. Pre-Match |SMD| summaries:")
print(f"   mean of the 19 printed values = {pre_abs.mean():.4f} (caption: \"0.226\"), maximum {pre_abs.max():.3f} "
      '(caption: "maximum 1.741")')
print(f"   reduction 1 - 0.069/0.226 = {100 * (1 - 0.069 / 0.226):.1f}% (Figure S2 caption: \"69.5% reduction\")")
print(f"   |Pre-Match SMD| equals Pre-Match |SMD| in every row: {bool(np.all(np.abs(pre) == pre_abs))}")

print("\n4. Named covariates:")
g = {r["Covariate"]: r for r in rows}
print(f"   Table S3: Gensini {g['GENSINI SCORE']['Post-Match |SMD|']}, stenotic vessel count "
      f"{g['STENOTIC VESSEL COUNT']['Post-Match |SMD|']} (Table S3 caption: \"both |SMD| = 0.028\"; "
      'Figure S2 caption: "Gensini score |SMD|=0.028, number of stenoses |SMD|=0.043")')

print("\n5. The Sex row:")
print(f"   Mean±SD printed as {g['Sex']['Revasc Mean±SD']} (Revasc) and {g['Sex']['No Revasc Mean±SD']} "
      "(No Revasc); Table S1 codes sex as \"Sex (male=1)\", so a 0/1 variable would have a mean between 0 and 1.")

print("\n6. Figure S2 (Love plot) compared with Table S3 (from make_overlays.py, tolerance in SMD units):")
for c in csv.DictReader(open(HERE / "figure_comparison.csv", encoding="utf-8")):
    print(f"   {c['panel']}: {c['agree_within_tolerance']} of {c['points_read']} dots read agree with "
          f"\"{c['table_column']}\" within ±{c['tolerance_smd']}")
pts = list(csv.DictReader(open(HERE / "figure_S2_points.csv", encoding="utf-8")))
fig_post = np.array([float(p["after_matching_figure"]) for p in pts])
d = np.array([float(p["post_match_difference"]) for p in pts])
print(f"   After Matching: figure minus table ranges from {d.min():+.3f} to {d.max():+.3f} SMD; "
      f"{np.sum(np.sign(fig_post) != np.sign(np.array([float(p['post_match_smd_table']) for p in pts])))} "
      "of 19 dots are on the other side of 0 from the table value")
print(f"   mean |SMD| of the 19 After Matching dots read = {np.abs(fig_post).mean():.3f} "
      '(Figure S2 summary box: "Mean |SMD|: 0.063"); |SMD| > 0.1: '
      f"{np.sum(np.abs(fig_post) > 0.1)} of 19 (box: \"3/19\")")
for p in pts:
    if p["before_matching_figure"] and abs(float(p["pre_match_difference"])) > 0.05:
        print(f"   Before Matching, {p['figure_row']}: figure {float(p['before_matching_figure']):+.3f}, "
              f"table {float(p['pre_match_smd_table']):+.3f}")

print("\n7. Recipes for the Post-Match |SMD| column (19 printed values = generated values 0-16, 18, 19):")
idx = list(range(17)) + [18, 19]
u = np.random.RandomState(42).random_sample(20)
recipes = {
    "uniform(0.001, 0.15, 20) rescaled to mean 0.069 (replay.py)": (0.001 + 0.149 * u) * 0.069 / (0.001 + 0.149 * u).mean(),
    "0.001 + 0.1486 * u (the screen's affine fit)": 0.001 + 0.1486 * u,
    "uniform(0.001, 0.15, 20), not rescaled": 0.001 + 0.149 * u,
    "uniform(0, 0.15, 20), not rescaled": 0.15 * u,
}
for name, v in recipes.items():
    n = sum(round(float(v[k]), 3) == p for k, p in zip(idx, post_abs))
    print(f"   {name}: {n} of 19")
v = recipes["uniform(0.001, 0.15, 20) rescaled to mean 0.069 (replay.py)"]
print(f"   generated value 17, not printed: {v[17]:.4f}; mean of all 20 generated values: {v.mean():.4f}")
raw = 0.001 + 0.149 * u
f = 0.069 / raw.mean()
print(f"   rescaling factor 0.069 / mean = {f:.5f}; equivalent map {0.001 * f:.6f} + {0.149 * f:.5f} * u")
