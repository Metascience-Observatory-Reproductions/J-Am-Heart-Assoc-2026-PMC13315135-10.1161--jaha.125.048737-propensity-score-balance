"""Regenerate the post-match columns of Supplementary Table S3 with NumPy and compare them
with the published table (table_S3.csv).

Recipe (NumPy legacy RandomState, seed 42):
  1. abs_smd = np.random.uniform(0.001, 0.15, 20)      -> draws 0-19
  2. abs_smd = abs_smd * 0.069 / abs_smd.mean()        -> the 20 values now average 0.069
  3. sign    = np.random.choice([-1, 1], 20)           -> 20 more draws (32-bit words)
  4. the table prints values 0-16 and 18-19 (value 17 is not printed), to 3 decimals:
     "Post-Match |SMD|" = abs_smd, "Post-Match SMD" = sign * abs_smd.

Writes compare.csv and exits non-zero unless all 38 cells (19 rows x 2 columns) reproduce.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# --- generate --------------------------------------------------------------------------
np.random.seed(42)
abs_smd = np.random.uniform(0.001, 0.15, 20)
abs_smd = abs_smd * 0.069 / abs_smd.mean()
sign = np.random.choice([-1, 1], 20)
signed_smd = sign * abs_smd
PRINTED = list(range(17)) + [18, 19]          # generated value 17 does not appear in the table

# --- compare ---------------------------------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table_S3.csv", encoding="utf-8")))
assert len(rows) == len(PRINTED) == 19


def diff(pub, gen):
    d = pub - gen
    return "0" if d == 0 else f"{d:.2e}"


out = []
ok_abs = ok_signed = 0
for table_row, (r, k) in enumerate(zip(rows, PRINTED), start=1):
    pub_abs = float(r["Post-Match |SMD|"])
    pub_signed = float(r["Post-Match SMD"])
    g_abs = float(abs_smd[k])
    g_signed = float(signed_smd[k])
    # printed at 3 decimals: reproduced when round(generated, 3) equals the printed value
    ok_abs += round(g_abs, 3) == pub_abs
    ok_signed += round(g_signed, 3) == pub_signed
    out.append({
        "table_row": table_row,
        "covariate": r["Covariate"],
        "generated_index": k,
        "post_match_smd_published": r["Post-Match SMD"],
        "post_match_smd_generated": repr(g_signed),
        "post_match_smd_diff": diff(pub_signed, g_signed),
        "post_match_abs_smd_published": r["Post-Match |SMD|"],
        "post_match_abs_smd_generated": repr(g_abs),
        "post_match_abs_smd_diff": diff(pub_abs, g_abs),
    })

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print("NumPy legacy RandomState, seed 42: uniform(0.001, 0.15, 20) rescaled to mean 0.069, "
      "then choice([-1, 1], 20) for the signs")
print(f'"Post-Match |SMD|": {ok_abs} of 19 cells reproduced')
print(f'"Post-Match SMD":   {ok_signed} of 19 cells reproduced (value and sign)')
print(f"Generated value 17 (not printed): {abs_smd[17]:.3f}")
n_ok = ok_abs + ok_signed
print(f"\n{n_ok} of 38 Table S3 cells reproduced.")
sys.exit(0 if n_ok == 38 else 1)
