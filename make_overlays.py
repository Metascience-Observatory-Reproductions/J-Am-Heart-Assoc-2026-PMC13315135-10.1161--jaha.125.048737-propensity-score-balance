"""Compare Supplementary Table S3 with Supplementary Figure S2 (the Love plot).

Reads the figure image from the supplementary DOCX (sources/figure_S2.png, extracted from
JAH3-15-e048737-s001.docx as word/media/image2.png), table_S3.csv and compare.csv, and writes:
  figure_S2_points.csv          the SMD of every dot read off the figure, next to the table's value
  figure_comparison.csv         the agreement counts
  overlays/figure_S2_overlay.png  the figure as published, and with the table's values drawn on it

The x calibration comes from the figure's own ticks only (see the constants below).
"""

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from scipy import ndimage

HERE = Path(__file__).resolve().parent
IMG = HERE / "sources" / "figure_S2.png"

# --- axis calibration from the figure's own ticks (pixel columns of the 4168 x 2959 image) ----
X_PIX_AT_0_0 = 1464.0   # tick "0.0": centre of the solid vertical line at SMD 0 (pixels 1462-1466)
X_PIX_AT_1_5 = 3638.0   # tick "1.5": centre of the dotted grid line at SMD 1.5 (pixels 1637-1639 + 2000)
PX_PER_UNIT = (X_PIX_AT_1_5 - X_PIX_AT_0_0) / 1.5
DOT_RADIUS_PX = 20      # every unobstructed dot is 41 pixels wide
TOL = 0.005             # agreement tolerance in SMD units (about 7 pixels)
CHECK_TICKS = False     # True draws a short mark at every labelled tick, to check the calibration


def smd_to_px(v):
    return X_PIX_AT_0_0 + v * PX_PER_UNIT


def px_to_smd(x):
    return (x - X_PIX_AT_0_0) / PX_PER_UNIT


# Figure rows, top to bottom, and the Table S3 row each one is
FIG_ROWS = [
    ("Number of major epicardial coronary vessels with >=1 stenosis >=50%", "STENOTIC VESSEL COUNT"),
    ("Gensini score", "GENSINI SCORE"),
    ("Diastolic BP", "DIASTOLIC BLOOD PRESSURE"),
    ("Waist-hip ratio", "WHR"),
    ("Antihypertensive medication", "ANTIHYPERTENSIVE USE"),
    ("Statin use", "STATIN USE"),
    ("Sex", "Sex"),
    ("Smoking status", "SMOKING STATUS"),
    ("BMI", "BMI"),
    ("Diabetes mellitus", "DIABETES MELLITUS"),
    ("LDL cholesterol", "LDL CHOLESTEROL_"),
    ("History of premature CAD", "FAMILY HISTORY OF PREMATURE CAD"),
    ("Age", "Age"),
    ("Systolic BP", "SYSTOLIC BLOOD PRESSURE"),
    ("HDL cholesterol", "HDL CHOLESTEROL"),
    ("eGFR", "eGFR_"),
    ("History of hyperlipidemia", "HISTORY HLP"),
    ("Triglycerides", "TRIGLYCERIDES"),
    ("Left-ventricular ejection fraction", "LVEF"),
]

img = np.asarray(Image.open(IMG).convert("RGB")).astype(int)
r, g, b = img[..., 0], img[..., 1], img[..., 2]
plot_area = np.zeros(r.shape, bool)
plot_area[190:2790, 820:4130] = True
blue_px = (b > 180) & (r < 110) & (g > 100) & (g < 150) & plot_area
red_px = (r > 200) & (g < 110) & (b < 100) & plot_area


def components(mask):
    lab, n = ndimage.label(mask)
    out = []
    for i in range(1, n + 1):
        ys, xs = np.nonzero(lab == i)
        if len(ys) < 150 or ys.max() - ys.min() > 45:   # skip specks and the legend swatches
            continue
        if xs.max() - xs.min() > 60:
            continue
        out.append((xs.min(), xs.max(), ys.min(), ys.max(), len(ys)))
    return out


blue = sorted(components(blue_px), key=lambda c: c[2])
red = components(red_px)
assert len(blue) == 19, len(blue)

table = {row["Covariate"]: row for row in csv.DictReader(open(HERE / "table_S3.csv", encoding="utf-8"))}
reproduced = {row["covariate"] for row in csv.DictReader(open(HERE / "compare.csv", encoding="utf-8"))
              if round(float(row["post_match_smd_generated"]), 3) == float(row["post_match_smd_published"])}

points = []
for (label, cov), bc in zip(FIG_ROWS, blue):
    by = (bc[2] + bc[3]) / 2
    bx = (bc[0] + bc[1]) / 2
    # red dot of the same row; it is drawn under the blue dot and may be partly or wholly hidden
    rc = [c for c in red if abs((c[2] + c[3]) / 2 - by) < 5]
    if not rc:
        rx, red_state = None, "hidden behind the blue dot"
    else:
        c = rc[0]
        if c[1] - c[0] >= 2 * DOT_RADIUS_PX - 1:
            rx, red_state = (c[0] + c[1]) / 2, "whole"
        elif (c[0] + c[1]) / 2 < bx:          # covered on its right side: left edge is real
            rx, red_state = c[0] + DOT_RADIUS_PX, "partly hidden (from left edge)"
        else:
            rx, red_state = c[1] - DOT_RADIUS_PX, "partly hidden (from right edge)"
    t = table[cov]
    post_fig = px_to_smd(bx)
    pre_fig = None if rx is None else px_to_smd(rx)
    points.append({
        "figure_row": label, "table_covariate": cov, "y_pixel": by,
        "after_matching_figure": round(post_fig, 4),
        "post_match_smd_table": t["Post-Match SMD"],
        "post_match_difference": round(post_fig - float(t["Post-Match SMD"]), 4),
        "post_match_reproduced_by_generator": cov in reproduced,
        "before_matching_figure": "" if pre_fig is None else round(pre_fig, 4),
        "pre_match_smd_table": t["Pre-Match SMD"],
        "pre_match_difference": "" if pre_fig is None else round(pre_fig - float(t["Pre-Match SMD"]), 4),
        "before_matching_dot": red_state,
        "_bx": bx, "_rx": rx,
    })

with open(HERE / "figure_S2_points.csv", "w", newline="", encoding="utf-8") as f:
    keys = [k for k in points[0] if not k.startswith("_")]
    w = csv.DictWriter(f, keys)
    w.writeheader()
    w.writerows([{k: p[k] for k in keys} for p in points])

n_post_agree = sum(abs(p["post_match_difference"]) <= TOL for p in points)
pre_meas = [p for p in points if p["before_matching_figure"] != ""]
n_pre_agree = sum(abs(p["pre_match_difference"]) <= TOL for p in pre_meas)
comparison = [
    {"panel": "Figure S2, After Matching (blue dots)", "table_column": "Post-Match SMD",
     "plotted_points": 19, "table_values": 19, "points_read": 19,
     "agree_within_tolerance": n_post_agree, "tolerance_smd": TOL,
     "table_values_reproduced_by_generator": len(reproduced)},
    {"panel": "Figure S2, Before Matching (red dots)", "table_column": "Pre-Match SMD",
     "plotted_points": 19, "table_values": 19, "points_read": len(pre_meas),
     "agree_within_tolerance": n_pre_agree, "tolerance_smd": TOL,
     "table_values_reproduced_by_generator": 0},
]
with open(HERE / "figure_comparison.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(comparison[0]))
    w.writeheader()
    w.writerows(comparison)
for c in comparison:
    print(f'{c["panel"]}: {c["agree_within_tolerance"]} of {c["points_read"]} dots read agree with '
          f'Table S3 "{c["table_column"]}" within +/-{TOL}')

# --- overlay image --------------------------------------------------------------------------
crop = (0, 0, img.shape[1], img.shape[0])        # whole figure: title, axes, legend, summary box
scale = 0.5                                      # 4168 px -> 2084 px per panel
pil = Image.open(IMG).convert("RGB")
small = np.asarray(pil.resize((int(pil.width * scale), int(pil.height * scale)), Image.LANCZOS))

fig, axes = plt.subplots(2, 1, figsize=(2084 / 200, 2 * 1480 / 200 + 0.9), dpi=200)
for ax in axes:
    ax.imshow(small)
    ax.set_axis_off()
axes[0].set_title("Supplementary Figure S2 as published (image from JAH3-15-e048737-s001.docx)", fontsize=8)
ax = axes[1]
for p in points:
    y = p["y_pixel"] * scale
    post = float(p["post_match_smd_table"])
    pre = float(p["pre_match_smd_table"])
    ax.plot(smd_to_px(post) * scale, y, marker="D", ms=7, mfc="none", mec="red", mew=1.6, ls="none")
    ax.plot(smd_to_px(pre) * scale, y, marker="s", ms=7, mfc="none", mec="#1040ff", mew=1.6, ls="none")
    ax.plot([p["_bx"] * scale, smd_to_px(post) * scale], [y, y], color="red", lw=0.8)
if CHECK_TICKS:
    for v in (0.0, 0.5, 1.0, 1.5):
        ax.plot([smd_to_px(v) * scale] * 2, [2797 * scale, 2830 * scale], color="magenta", lw=1)
ax.plot([], [], marker="D", ms=6, mfc="none", mec="red", mew=1.6, ls="none",
        label='Table S3 "Post-Match SMD" (reproduced by the generator)')
ax.plot([], [], marker="s", ms=6, mfc="none", mec="#1040ff", mew=1.6, ls="none",
        label='Table S3 "Pre-Match SMD" (not reproduced)')
ax.plot([], [], color="red", lw=0.8, label="from the figure's After Matching dot to the table value")
ax.legend(loc="lower center", bbox_to_anchor=(0.5, -0.11), ncol=2, fontsize=6.5, frameon=False)
ax.set_title(f"Fig. S2: {n_post_agree} of 19 After Matching dots and {n_pre_agree} of {len(pre_meas)} readable "
             f"Before Matching dots equal a Table S3 value (±{TOL} SMD)", fontsize=8)
fig.tight_layout()
(HERE / "overlays").mkdir(exist_ok=True)
fig.savefig(HERE / "overlays" / "figure_S2_overlay.png", dpi=200)
print("wrote overlays/figure_S2_overlay.png")
