# Reproducing data in "Cardiac Biomarkers to Refine Pretest Probability for Coronary Obstruction and Predict Survival After Revascularization in Chronic Coronary Syndrome" with a random number generator

**Summary**

- All 19 rows of the two post-matching columns of **Supplementary Table S3** ("Post-Match SMD"
  and "Post-Match |SMD|", 38 cells) equal the output of NumPy's legacy generator after
  `np.random.seed(42)`.
- Recipe: 20 values `np.random.uniform(0.001, 0.15, 20)`, rescaled so that their mean is 0.069,
  with signs from `np.random.choice([-1, 1], 20)`. The table prints values 0–16 and 18–19;
  value 17 does not appear.
- The paper presents these numbers as the covariate balance achieved by its propensity score
  matching (572 pairs), which underlies the revascularization × NT-proBNP analysis of Figure 4.
  No simulation or placeholder values are mentioned.
- The paper's "mean |SMD| 0.069" is the mean of the 20 generated values. Supplementary
  Figure S2, which the paper says visualises the same balance, plots other numbers: 2 of its
  19 "After Matching" dots agree with the table.

**Paper.** Teren A., Netto J., Thiery J., Thiele H., Stellbrink C., Lawin D., Lawrenz T.,
Derda A. A., Henger S., Kirsten H., Scholz M., Kaiser T. "Cardiac Biomarkers to Refine Pretest
Probability for Coronary Obstruction and Predict Survival After Revascularization in Chronic
Coronary Syndrome." *Journal of the American Heart Association* 2026; 15(11): e048737.
[doi:10.1161/JAHA.125.048737](https://doi.org/10.1161/JAHA.125.048737) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13315135).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article
   ([doi:10.1161/JAHA.125.048737](https://doi.org/10.1161/JAHA.125.048737)) and download its
   Supplemental Material, the Word file `JAH3-15-e048737-s001.docx`
   (<https://www.ahajournals.org/doi/suppl/10.1161/JAHA.125.048737>, also in the PMC Open Access
   files of PMC13315135). Go to **Supplementary Table S3, "Propensity Score Matching Covariate
   Balance"**. The reproduced cells are the last two columns, "Post-Match SMD" and
   "Post-Match |SMD|", all 19 covariate rows (Age to DIASTOLIC BLOOD PRESSURE).
   `table_S3.csv` in this repository is a transcription of the whole table, every row and column.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/J-Am-Heart-Assoc-2026-PMC13315135-10.1161--jaha.125.048737-propensity-score-balance.git
   cd J-Am-Heart-Assoc-2026-PMC13315135-10.1161--jaha.125.048737-propensity-score-balance
   ```
3. **Install.** Python 3 and NumPy. The replay uses NumPy's legacy `RandomState` (what
   `np.random.seed` sets), whose stream has not changed between NumPy versions.
   ```
   pip install -r requirements.txt
   ```
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   NumPy legacy RandomState, seed 42: uniform(0.001, 0.15, 20) rescaled to mean 0.069, then choice([-1, 1], 20) for the signs
   "Post-Match |SMD|": 19 of 19 cells reproduced
   "Post-Match SMD":   19 of 19 cells reproduced (value and sign)
   Generated value 17 (not printed): 0.079

   38 of 38 Table S3 cells reproduced.
   ```
   Success is the last line `38 of 38 Table S3 cells reproduced.` and exit status 0. The script
   also writes `compare.csv`, with the published value, the exact generated value and their
   difference for every cell.
5. **Check it by hand, without this repository's code.** In any Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   v = np.random.uniform(0.001, 0.15, 20)
   v = v * 0.069 / v.mean()
   s = np.random.choice([-1, 1], 20)
   print(np.round(s[:5] * v[:5], 3))
   ```
   Output: `[-0.057 -0.142  0.11   0.09   0.024]`. These are the "Post-Match SMD" cells of
   Table S3 for Age (−0.057), Sex (−0.142), BMI (0.110), WHR (0.090) and SMOKING STATUS (0.024).

## Table

Supplementary Table S3 has 19 covariate rows and the columns "Revasc Mean±SD", "No Revasc
Mean±SD", "Pre-Match SMD", "Pre-Match |SMD|", "Post-Match SMD" and "Post-Match |SMD|". Its caption
(supplementary file `JAH3-15-e048737-s001.docx`):

> "Covariate balance before and after propensity score matching in patients with obstructive
> coronary artery disease and NT-proBNP ≥150 pg/mL. Standardized mean differences (SMD) quantify
> covariate imbalance; |SMD| <0.1 indicates excellent balance, <0.15 good balance. Matching used
> one-to-one nearest-neighbor without replacement (caliper 0.2 SD of logit propensity score) with
> 19 confounders. Pre-matching mean |SMD| = 0.226 decreased to post-matching mean |SMD| = 0.069,
> with all covariates achieving |SMD| <0.15."

The article refers to it as follows:

- Methods (Statistical Analysis): "Matching quality was assessed using standardized mean
  differences (SMD), with |SMD| <0.1 indicating excellent balance and |SMD| <0.2 considered
  acceptable. Covariate balance is detailed in Table S3 and visualized in Figure S2."
- Results: "Excellent covariate balance was achieved (mean absolute SMD 0.069, range
  0.001–0.142; Table S3, Figure S2), with all covariates showing |SMD| <0.15."
- Figure 4 legend: "from propensity score matched analysis (19 confounders, 572 matched pairs,
  mean |SMD|=0.069)".
- Discussion: "Despite rigorous propensity score matching achieving good balance (mean |SMD|
  0.069) with 19 confounders, unmeasured confounding cannot be excluded".
- Methods: "Statistical analyses were performed using SPSS version 29.0 and R statistical
  software."
- Data availability: "The data that support the findings of this study are available from the
  Leipzig Research Centre for Civilization Diseases (LIFE), University of Leipzig. Restrictions
  apply to the availability of these data".

The only random procedures the article describes are bootstrap validations (250 and 500
iterations). It does not say that any table values were simulated, generated or provisional.

## Finding

```python
import numpy as np

np.random.seed(42)                                   # NumPy legacy RandomState, seed 42

# Absolute post-matching SMDs: 20 uniform values between 0.001 and 0.15 (draws 0-19)
abs_smd = np.random.uniform(0.001, 0.15, 20)

# Rescale them so that the 20 values average exactly 0.069
abs_smd = abs_smd * 0.069 / abs_smd.mean()

# Signs: 20 picks of -1 or +1, continuing the same stream
sign = np.random.choice([-1, 1], 20)

# Table S3 prints values 0-16 and 18-19, in its row order (value 17 is not printed)
rows = list(range(17)) + [18, 19]
covariates = ["Age", "Sex", "BMI", "WHR", "SMOKING STATUS", "DIABETES MELLITUS", "STATIN USE",
              "ANTIHYPERTENSIVE USE", "FAMILY HISTORY OF PREMATURE CAD", "eGFR_", "LDL CHOLESTEROL_",
              "HDL CHOLESTEROL", "TRIGLYCERIDES", "LVEF", "GENSINI SCORE", "STENOTIC VESSEL COUNT",
              "HISTORY HLP", "SYSTOLIC BLOOD PRESSURE", "DIASTOLIC BLOOD PRESSURE"]

print("Covariate,Post-Match SMD,Post-Match |SMD|")
for name, k in zip(covariates, rows):
    post_match_smd = sign[k] * abs_smd[k]            # column "Post-Match SMD"
    post_match_abs_smd = abs_smd[k]                  # column "Post-Match |SMD|"
    print(f"{name},{post_match_smd:.3f},{post_match_abs_smd:.3f}")
```

- **Distribution.** `uniform(0.001, 0.15)`: the lower bound is the "0.001" the Results give as the
  minimum, and the upper bound is the caption's "<0.15" threshold. After rescaling, the 20 values
  average 0.069 exactly, the mean the caption, Results, Figure 4 legend and Discussion report.
- **Stream positions.** The magnitudes are draws 0–19; the signs are the next 20 draws, taken by
  `choice`. All 19 printed rows use magnitude draws 0–16, 18 and 19; the 18th value (draw 17,
  0.079) is not printed. The signs reproduce with the same skip or with 19 signs taken in row
  order (see Technical notes).
- **Derived column.** "Post-Match |SMD|" is the absolute value of "Post-Match SMD" in every row.
- **Equivalent fit.** The rescaling is the same as an affine map `a + b·u` of the uniform draws;
  the screen's own fit `0.001 + 0.1486·u` also reproduces all 19 magnitudes (`checks.py`, item 7).
  The rescaled recipe is shown because it explains the reported mean of 0.069.
- The paper does not say these values were simulated.

Run and check it with the steps in "How to reproduce".

## Published vs generated values

From `compare.csv` (generated values rounded to 3 decimals, as printed; "Draw" is the
position of the magnitude in the 20 generated values).

<table>
<tr><th rowspan="2">Row</th><th rowspan="2">Covariate</th><th rowspan="2">Draw</th><th colspan="2">Post-Match SMD</th><th colspan="2">Post-Match |SMD|</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>Age</td><td>0</td><td>-0.057</td><td>-0.057</td><td>0.057</td><td>0.057</td></tr>
<tr><td>2</td><td>Sex</td><td>1</td><td>-0.142</td><td>-0.142</td><td>0.142</td><td>0.142</td></tr>
<tr><td>3</td><td>BMI</td><td>2</td><td>0.110</td><td>0.110</td><td>0.110</td><td>0.110</td></tr>
<tr><td>4</td><td>WHR</td><td>3</td><td>0.090</td><td>0.090</td><td>0.090</td><td>0.090</td></tr>
<tr><td>5</td><td>SMOKING STATUS</td><td>4</td><td>0.024</td><td>0.024</td><td>0.024</td><td>0.024</td></tr>
<tr><td>6</td><td>DIABETES MELLITUS</td><td>5</td><td>0.024</td><td>0.024</td><td>0.024</td><td>0.024</td></tr>
<tr><td>7</td><td>STATIN USE</td><td>6</td><td>0.010</td><td>0.010</td><td>0.010</td><td>0.010</td></tr>
<tr><td>8</td><td>ANTIHYPERTENSIVE USE</td><td>7</td><td>-0.130</td><td>-0.130</td><td>0.130</td><td>0.130</td></tr>
<tr><td>9</td><td>FAMILY HISTORY OF PREMATURE CAD</td><td>8</td><td>0.090</td><td>0.090</td><td>0.090</td><td>0.090</td></tr>
<tr><td>10</td><td>eGFR_</td><td>9</td><td>0.106</td><td>0.106</td><td>0.106</td><td>0.106</td></tr>
<tr><td>11</td><td>LDL CHOLESTEROL_</td><td>10</td><td>-0.004</td><td>-0.004</td><td>0.004</td><td>0.004</td></tr>
<tr><td>12</td><td>HDL CHOLESTEROL</td><td>11</td><td>0.145</td><td>0.145</td><td>0.145</td><td>0.145</td></tr>
<tr><td>13</td><td>TRIGLYCERIDES</td><td>12</td><td>-0.125</td><td>-0.125</td><td>0.125</td><td>0.125</td></tr>
<tr><td>14</td><td>LVEF</td><td>13</td><td>0.033</td><td>0.033</td><td>0.033</td><td>0.033</td></tr>
<tr><td>15</td><td>GENSINI SCORE</td><td>14</td><td>-0.028</td><td>-0.028</td><td>0.028</td><td>0.028</td></tr>
<tr><td>16</td><td>STENOTIC VESSEL COUNT</td><td>15</td><td>0.028</td><td>0.028</td><td>0.028</td><td>0.028</td></tr>
<tr><td>17</td><td>HISTORY HLP</td><td>16</td><td>0.046</td><td>0.046</td><td>0.046</td><td>0.046</td></tr>
<tr><td>18</td><td>SYSTOLIC BLOOD PRESSURE</td><td>18</td><td>-0.065</td><td>-0.065</td><td>0.065</td><td>0.065</td></tr>
<tr><td>19</td><td>DIASTOLIC BLOOD PRESSURE</td><td>19</td><td>-0.044</td><td>-0.044</td><td>0.044</td><td>0.044</td></tr>
</table>

## Figure S2 compared with Supplementary Table S3

The Methods say covariate balance "is detailed in Table S3 and visualized in Figure S2". Figure
S2 (a Love plot, a raster image in the same Word file) plots one "Before Matching" (red) and one
"After Matching" (blue) dot per covariate. `make_overlays.py` reads each dot's centre and
converts it to SMD with the figure's own ticks (0.0 and 1.5). One pixel of the image is 0.0007
SMD; the tolerance is ±0.005. From `figure_comparison.csv`:

| panel | plotted dots | dots readable | table values | agree (±0.005) |
|---|---|---|---|---|
| After Matching (blue) vs "Post-Match SMD" | 19 | 19 | 19 (all reproduced by the generator) | 2 |
| Before Matching (red) vs "Pre-Match SMD" | 19 | 17 | 19 (none reproduced) | 2 |

- **After Matching.** The figure does not plot the table's post-matching values. Only HDL
  cholesterol and history of hyperlipidemia agree. The other dots are between 0.056 below and
  0.193 above the table value, and 7 of 19 are on the other side of zero. Example: triglycerides
  +0.068 in the figure, −0.125 in the table. The figure's own summary box ("Mean |SMD|: 0.063" and
  "Variables with |SMD| > 0.1: 3/19" under "After Matching") matches the dots read from the figure
  (mean 0.063, 3 of 19 above 0.1). It does not match the table (mean 0.0685, 6 of 19 above 0.1).
- **Before Matching.** Two dots agree (stenotic vessel count, 1.741; history of premature CAD).
  The others differ by up to 0.17. Example: diastolic BP −0.345 in the figure, −0.203 in the
  table. The red dots for waist-hip ratio and statin use are hidden behind the blue dots and
  cannot be read.
- The image's own title reads "Supplementary Figure S4: Propensity Score Matching Quality
  Assessment".

## Figure overlays

Top: Figure S2 as published. Bottom: the same image with Table S3 drawn on it. Red diamond:
"Post-Match SMD", the cells the generator reproduces. Blue square: "Pre-Match SMD". Thin red
line: from the figure's After Matching dot to the table's value.

![Fig. S2: published, and with the Table S3 values drawn on top](overlays/figure_S2_overlay.png)

Fig. S2 of Teren et al. 2026 (CC BY-NC 4.0), with the Table S3 values drawn on top.

## Supporting observations (`python checks.py`)

1. **The pre-matching columns follow mostly from the printed group means and SDs.** Recomputing
   (mean₁ − mean₂)/√((SD₁² + SD₂²)/2) gives the printed "Pre-Match SMD" for 7 of 19 rows at 3
   decimals and 13 of 19 within 0.005. The six exceptions include WHR (0.125 recomputed, 0.154
   printed) and family history of premature CAD (0.089 against 0.069). The post-matching
   columns cannot be checked this way: the table gives no means or SDs for the matched cohort.
2. **Text and table disagree on the range.** The Results give "range 0.001–0.142". The table's
   post-matching |SMD| run from 0.004 to 0.145. 0.001 is the lower bound of the recipe's
   `uniform(0.001, 0.15)`.
3. **The reported mean is the generator's mean.** The 19 printed post-matching values average
   0.0685. The 20 generated values, including the unprinted value 17, average exactly 0.069.
4. **Counts below 0.1.** 13 of 19 post-matching values are below 0.1. The Figure S2 caption says
   "15/19 (78.9%) achieve Austin criterion (|SMD|<0.1)" and the figure's box says 3/19 are above
   0.1.
5. **Named covariates.** The Table S3 caption gives "both |SMD| = 0.028" for the Gensini score
   and the stenosis count, as the table prints. The Figure S2 caption gives "number of stenoses
   |SMD|=0.043".
6. **Pre-matching summaries.** The 19 printed pre-matching |SMD| average 0.2304. The caption
   says 0.226; the Figure S2 box says 0.237. The maximum, 1.741, agrees.
7. **The Sex row.** Its means are printed as 126.30±44.09 and 131.20±46.39. Supplementary
   Table S1 lists sex as "Sex (male=1)", and a 0/1 variable has a mean between 0 and 1.
8. **Recipes compared.** For the 19 printed magnitudes: the rescaled recipe reproduces 19, the
   screen's affine fit 19, `uniform(0.001, 0.15)` without rescaling 15, and `uniform(0, 0.15)`
   11.

## Not explained

- **Generated value 17 (0.079)** is not printed. The table has 19 rows; the recipe makes 20
  values. A covariate may have been dropped from a 20-row list, but the paper does not say so.
- **The pre-matching columns and group means/SDs** are not reproduced by any generator. A CPU
  `rngdetect screen` of the table's eight numeric columns (27 sequences tested against the
  NumPy, Python, R and Stata streams of the main index) found only the post-matching |SMD|
  column (`screen/`). Six pre-matching SMDs do not follow from the printed means and SDs
  (observation 1).
- **Figure S2** plots values that are not in Table S3 for 17 of 19 After Matching dots. Where
  those values come from is not known.

## Open checks

- Whether the Figure S2 dot values are themselves generator output: the raster image gives
  them only to about a pixel (0.0007 SMD), too coarse for the screen.
- The VBA, Analysis ToolPak and SPSS generator indexes were not searched for the pre-matching
  columns. The Methods name SPSS 29.0.
- No preprint, thesis or earlier version of this work was looked for.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## Technical notes

- `np.random.uniform(low, high, n)` is `low + (high - low) * random_sample(n)`. Each draw uses
  two 32-bit words of the Mersenne Twister, so the 20 magnitudes use words 0–39.
- `np.random.choice([-1, 1], 20)` calls the legacy `randint(0, 2)`. Each call takes one 32-bit
  word and keeps its lowest bit, so the signs use words 40–59; index 0 gives −1.
- The last three signs (values 17, 18, 19) are all −1. Printing values 18 and 19 for the last
  two rows, or taking 19 signs in row order, gives the same signs, so the sign column does not
  show which was done.
- The rescaling factor is 0.069 / mean = 0.99714. The fitted map is
  `0.000997 + 0.14857·u`, inside the range of affine maps that reproduce all 19 printed
  magnitudes.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | JAH3-15-e048737-s001.docx, Table S3 (table 4), Post-Match \|SMD\| rows 1-17 | `np.random.seed(42)`, then `0.001 + 0.1486 * np.random.random_sample(17)` | `rng(42)`, then `0.001 + 0.1486 * rand(17, 1)` | 0–16 | 17 of 17 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `table_S3.csv` | Supplementary Table S3, transcribed from `JAH3-15-e048737-s001.docx` (all rows and columns) |
| `replay.py` | regenerates the two post-matching columns with NumPy and writes `compare.csv` |
| `compare.csv` | published, generated and difference for all 38 cells |
| `checks.py` | consistency checks that need no generator |
| `make_overlays.py` | reads Figure S2's dots and writes the comparison files and the overlay |
| `figure_S2_points.csv` | every dot's SMD read from Figure S2, next to the table's value |
| `figure_comparison.csv` | agreement counts between Figure S2 and Table S3 |
| `overlays/figure_S2_overlay.png` | Figure S2 as published, and with Table S3 drawn on it |
| `screen/` | the CPU `rngdetect screen` input and result for Table S3's numeric columns |
| `requirements.txt` | Python packages (NumPy for `replay.py`; SciPy, matplotlib and Pillow for `make_overlays.py`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python make_overlays.py   # needs sources/figure_S2.png, word/media/image2.png from the supplementary .docx
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Sources of Funding). "This work was supported by the Leipzig Research Centre for Civilization Diseases, University of Leipzig, which is funded by means of the European Union, by the European Regional Development Fund, and by means of the Free State of Saxony within the framework of the excellence initiative."
