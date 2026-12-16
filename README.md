# Reproducing data in "Systematic Development and Characterization of Enzyme-Free, Borax-Crosslinked Microneedles for Glucose-Responsive Insulin Delivery and In Vivo Glycemic Mitigation" with a random number generator

**Summary**

- All 64 numeric cells of Supplementary Table S4, "STZ Diabetes Induction Outcomes per Animal" (body weight before and after, fasting plasma glucose before and after, for mice M01–M16), equal the output of NumPy's `np.random.default_rng(42)`, to all 3 printed decimals. The 16 TRUE/FALSE `Induction_success` cells follow as FPG_post > 300.
- The recipe is one program drawing in order: four `normal(mean, SD, 16)` blocks with round parameters (22.5 ± 1.8 g, a weight change of 1.3 ± 0.8 g, 105 ± 12 and 385 ± 46 mg·dL⁻¹), then `rng.choice(16, 2, replace=False)` picks M03 and M14, whose FPG_post is replaced by `normal(210, 25, 2)`, the two values below the 300 mg·dL⁻¹ enrolment cut.
- The paper presents the table as the outcome of its diabetes induction: "Individual induction outcomes are summarized in Supplementary Table S4" (Section 2.2.8). We found no statement that the values were simulated.
- The summary line printed under the table (382.1 ± 39.3 mg·dL⁻¹; 1.23 ± 0.93 g) is reproduced from the table's 14 TRUE rows with the n-divisor SD.

**Paper.** Dinh C. T., Nguyen L. P., Pham U. T., Nguyen A. M., Do H. T. M., Tran T. Q., Luu P. D., Doan T. D., Bui M. T. H., Nguyen D. T. "Systematic Development and Characterization of Enzyme-Free, Borax-Crosslinked Microneedles for Glucose-Responsive Insulin Delivery and In Vivo Glycemic Mitigation." *Pharmaceutics* 2025; 17(12): 1578.
[doi:10.3390/pharmaceutics17121578](https://doi.org/10.3390/pharmaceutics17121578) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12737151).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Download the paper's supplementary PDF from
   <https://www.mdpi.com/article/10.3390/pharmaceutics17121578/s1> (file
   `pharmaceutics-4002847-supplementary.pdf`, also in the Europe PMC record). Go to page 9,
   **Table S4. STZ Diabetes Induction Outcomes per Animal**: 16 rows (M01–M16) and the columns
   `BodyWeight_pre (g)`, `BodyWeight_post (g)`, `FPG_pre (mg·dL⁻¹)`, `FPG_post (mg·dL⁻¹)` and
   `Induction_success`, with a one-line summary under the table. `table_s4.csv` in this
   repository is a transcription of those 80 cells, so you can check it against the PDF.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Pharmaceutics-2025-PMC12737151-10.3390--pharmaceutics17121578-stz-mouse-induction-outcomes.git
   cd Pharmaceutics-2025-PMC12737151-10.3390--pharmaceutics17121578-stz-mouse-induction-outcomes
   ```
3. **Install.** Python 3, then
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's `Generator` with its default PCG64 bit generator
   (`np.random.default_rng`, NumPy 1.17 or later).
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Supplementary Table S4, np.random.default_rng(42):
     BodyWeight_pre (g)     16 of 16 cells reproduced
     BodyWeight_post (g)    16 of 16 cells reproduced
     FPG_pre (mg·dL⁻¹)      16 of 16 cells reproduced
     FPG_post (mg·dL⁻¹)     16 of 16 cells reproduced
     Induction_success      16 of 16 cells reproduced (FPG_post > 300)
     mice replaced by rng.choice(16, 2, replace=False): M03, M14
     their FPG_post before replacement would have been: 345.145, 395.778
     (BodyWeight_post from the rounded BodyWeight_pre instead: 15 of 16)

   80 of 80 cells reproduced (64 of 64 numeric, 16 of 16 TRUE/FALSE).
   ```
   Success is the last line `80 of 80 cells reproduced ...` and exit status 0. It writes
   `compare.csv` with the published value, the generator's exact output and the difference for
   every cell.
5. **Check it by hand, without this repository's code.** In a Python session with NumPy:
   ```python
   import numpy as np
   rng = np.random.default_rng(42)
   rng.standard_normal(2164)
   bw_pre = rng.normal(22.5, 1.8, 16)
   bw_loss = rng.normal(1.3, 0.8, 16)
   fpg_pre = rng.normal(105, 12, 16)
   print(np.round(bw_pre[:4], 3), np.round((bw_pre - bw_loss)[:2], 3), np.round(fpg_pre[:2], 3))
   ```
   prints `[23.589 24.745 27.563 19.423] [20.592 23.257] [102.836 105.169]`, which are, in Table S4:

   | printed | Table S4 cell |
   |---|---|
   | 23.589, 24.745, 27.563, 19.423 | `BodyWeight_pre (g)`, M01–M04 |
   | 20.592, 23.257 | `BodyWeight_post (g)`, M01–M02 |
   | 102.836, 105.169 | `FPG_pre (mg·dL⁻¹)`, M01–M02 |

## Table S4

The table sits in the paper's supplementary PDF (page 9), between the assay-validation tables
S1–S3 and the cytocompatibility and serum-biochemistry tables S5–S6. The Supplementary Materials
list it as "Table S4: STZ diabetes induction outcomes per animal".

- Main text, Section 2.2.8 (Animals, Diabetes Induction, Randomization and Blinding): "Male
  C57BL/6J mice, 56–70 days old (8–10 weeks) and weighing 23–28 g at allocation, were housed under
  standard conditions with ad libitum access to food and water. Type 1 diabetes was induced by
  intraperitoneal streptozotocin (55 mg kg−1 daily for 5 days). Mice with fasting plasma glucose
  (FPG) > 300 mg·dL−1 were considered diabetic and enrolled. Individual induction outcomes are
  summarized in Supplementary Table S4."
- Supplementary PDF, "STZ Diabetes Induction": "Fasting plasma glucose (FPG) was measured seven
  days after the last STZ dose using a calibrated glucometer. Mice with FPG > 300 mg·dL⁻¹ were
  considered diabetic and enrolled".
- Under the table: "Summary: 14/16 success (87.5%). Successful FPG_post mean ± SD = 382.1 ± 39.3
  mg·dL⁻¹. Body weight change (pre–post) in successful mice = 1.23 ± 0.93 g."
- Statistical Analysis (Section 2.2.10): "All analyses were performed using GraphPad Prism v9.0."
- Data Availability Statement: "Data are available from the corresponding author upon request."
- Acknowledgments: "During the preparation of this manuscript/study, the authors used ChatGPT 5.0
  for the purposes of drawing graphs." This concerns graphs; it does not mention generated data.

A search of the article and the supplement for "simulat", "synthetic", "seed", "random",
"hypothetical", "illustrat" and "example" finds no statement that Table S4, or any other
values, were simulated; "random" occurs only for the randomisation of animals to groups.

## Finding

```python
import numpy as np

N = 16                                         # mice M01-M16, Table S4 rows in order

rng = np.random.default_rng(42)                # one seed for the whole table
rng.standard_normal(2164)                      # draws 0-2163: used before this table (not identified)

# BodyWeight_pre (g): normal, mean 22.5, SD 1.8
bw_pre = rng.normal(22.5, 1.8, N)              # draws 2164-2179

# BodyWeight_post (g) = BodyWeight_pre minus a weight change drawn as normal(1.3, 0.8)
bw_change = rng.normal(1.3, 0.8, N)            # draws 2180-2195
bw_post = bw_pre - bw_change                   # unrounded BodyWeight_pre

# FPG_pre (mg/dL): normal, mean 105, SD 12
fpg_pre = rng.normal(105, 12, N)               # draws 2196-2211

# FPG_post (mg/dL): normal, mean 385, SD 46
fpg_post = rng.normal(385, 46, N)              # draws 2212-2227

# Two mice picked at random get a low FPG_post: normal, mean 210, SD 25
failed = rng.choice(N, 2, replace=False)       # gives rows 2 and 13 (M03 and M14)
fpg_post[failed] = rng.normal(210, 25, 2)

# Induction_success: FPG_post above the 300 mg/dL enrolment cut
success = fpg_post > 300

for i in range(N):
    print(f"M{i + 1:02d}", f"{bw_pre[i]:.3f}", f"{bw_post[i]:.3f}",
          f"{fpg_pre[i]:.3f}", f"{fpg_post[i]:.3f}", "TRUE" if success[i] else "FALSE")
```

- **Distributions.** Four normal blocks of 16 with round parameters: body weight 22.5 ± 1.8 g,
  weight change 1.3 ± 0.8 g, FPG_pre 105 ± 12 and FPG_post 385 ± 46 mg·dL⁻¹. The two replaced
  FPG_post values are normal 210 ± 25 mg·dL⁻¹.
- **Stream positions.** The blocks are consecutive standard-normal draws 2164–2227 of
  `default_rng(42)`, in the table's column order, followed by one `choice` call and two more
  normal draws. Each column runs down the rows M01–M16.
- **Derived columns.** `BodyWeight_post` is the *unrounded* `BodyWeight_pre` minus the weight
  change; with the rounded `BodyWeight_pre` 15 of 16 cells reproduce. `Induction_success` is
  `FPG_post > 300`.
- **The two failures.** Without the replacement, M03 and M14 would have FPG_post 345.145 and
  395.778, both above 300. The printed 222.127 and 183.061 are the replacement draws.
- The paper does not say that the values were simulated.
- Run and check it as in *How to reproduce*: `python replay.py` compares all 80 cells.

## Published vs generated values

Generated values rounded to the 3 printed decimals (`compare.csv` has the exact generator output
and the difference for every cell):

<table>
<tr><th rowspan="2">Mouse_ID</th><th colspan="2">BodyWeight_pre</th><th colspan="2">BodyWeight_post</th><th colspan="2">FPG_pre</th><th colspan="2">FPG_post</th><th colspan="2">Induction_success</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>M01</td><td>23.589</td><td>23.589</td><td>20.592</td><td>20.592</td><td>102.836</td><td>102.836</td><td>444.418</td><td>444.418</td><td>TRUE</td><td>TRUE</td></tr>
<tr><td>M02</td><td>24.745</td><td>24.745</td><td>23.257</td><td>23.257</td><td>105.169</td><td>105.169</td><td>466.803</td><td>466.803</td><td>TRUE</td><td>TRUE</td></tr>
<tr><td>M03</td><td>27.563</td><td>27.563</td><td>27.753</td><td>27.753</td><td>102.418</td><td>102.418</td><td>222.127</td><td>222.127</td><td>FALSE</td><td>FALSE</td></tr>
<tr><td>M04</td><td>19.423</td><td>19.423</td><td>18.925</td><td>18.925</td><td>95.239</td><td>95.239</td><td>385.639</td><td>385.639</td><td>TRUE</td><td>TRUE</td></tr>
<tr><td>M05</td><td>21.171</td><td>21.171</td><td>21.263</td><td>21.263</td><td>98.526</td><td>98.526</td><td>385.519</td><td>385.519</td><td>TRUE</td><td>TRUE</td></tr>
<tr><td>M06</td><td>21.391</td><td>21.391</td><td>20.077</td><td>20.077</td><td>102.878</td><td>102.878</td><td>380.489</td><td>380.489</td><td>TRUE</td><td>TRUE</td></tr>
<tr><td>M07</td><td>20.969</td><td>20.969</td><td>19.766</td><td>19.766</td><td>106.090</td><td>106.090</td><td>355.134</td><td>355.134</td><td>TRUE</td><td>TRUE</td></tr>
<tr><td>M08</td><td>20.560</td><td>20.560</td><td>19.635</td><td>19.635</td><td>112.257</td><td>112.257</td><td>316.664</td><td>316.664</td><td>TRUE</td><td>TRUE</td></tr>
<tr><td>M09</td><td>21.961</td><td>21.961</td><td>19.052</td><td>19.052</td><td>117.970</td><td>117.970</td><td>389.263</td><td>389.263</td><td>TRUE</td><td>TRUE</td></tr>
<tr><td>M10</td><td>20.310</td><td>20.310</td><td>18.571</td><td>18.571</td><td>101.468</td><td>101.468</td><td>349.656</td><td>349.656</td><td>TRUE</td><td>TRUE</td></tr>
<tr><td>M11</td><td>23.103</td><td>23.103</td><td>21.222</td><td>21.222</td><td>99.526</td><td>99.526</td><td>388.956</td><td>388.956</td><td>TRUE</td><td>TRUE</td></tr>
<tr><td>M12</td><td>22.593</td><td>22.593</td><td>22.038</td><td>22.038</td><td>110.252</td><td>110.252</td><td>348.474</td><td>348.474</td><td>TRUE</td><td>TRUE</td></tr>
<tr><td>M13</td><td>23.366</td><td>23.366</td><td>22.865</td><td>22.865</td><td>112.330</td><td>112.330</td><td>334.416</td><td>334.416</td><td>TRUE</td><td>TRUE</td></tr>
<tr><td>M14</td><td>23.414</td><td>23.414</td><td>22.084</td><td>22.084</td><td>99.790</td><td>99.790</td><td>183.061</td><td>183.061</td><td>FALSE</td><td>FALSE</td></tr>
<tr><td>M15</td><td>23.585</td><td>23.585</td><td>22.147</td><td>22.147</td><td>114.485</td><td>114.485</td><td>391.942</td><td>391.942</td><td>TRUE</td><td>TRUE</td></tr>
<tr><td>M16</td><td>21.828</td><td>21.828</td><td>22.013</td><td>22.013</td><td>116.755</td><td>116.755</td><td>411.647</td><td>411.647</td><td>TRUE</td><td>TRUE</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The summary line is reproduced with the n-divisor SD.** From the 14 TRUE rows: 14/16
   (87.5%); FPG_post mean 382.07, SD 39.30 with an n divisor (40.78 with n − 1); weight change
   mean 1.2265, SD 0.930 with an n divisor (0.965 with n − 1). The printed "382.1 ± 39.3" and
   "1.23 ± 0.93" are the n-divisor values, which is what NumPy's `np.std` returns by default.
2. **Induction_success follows the enrolment rule.** It equals FPG_post > 300 mg·dL⁻¹ in 16 of
   16 rows; the FALSE rows are M03 (222.127) and M14 (183.061).
3. **Body weights and the Methods.** Section 2.2.8 says the mice weighed "23–28 g at
   allocation". `BodyWeight_pre` is in 23–28 g for 7 of 16 mice; 9 are below 23 g (minimum
   19.423 g), all 9 among the 14 enrolled. `BodyWeight_post` is in 23–28 g for 2 of 16.
4. **Precision.** All 64 numeric cells are printed to 3 decimals (body weight to 0.001 g,
   glucose to 0.001 mg·dL⁻¹); the Supplementary Methods say FPG was measured "using a calibrated
   glucometer".
5. **Ranges.** Weight change runs from −0.190 to 2.997 g (3 mice gain weight: M03, M05, M16);
   FPG_pre runs from 95.239 to 117.970 mg·dL⁻¹.

No figure caption in the article or the supplement refers to Table S4 or to per-mouse induction
outcomes, so there is no figure comparison.

## Not explained

- **Draws 0–2163.** The table starts at standard-normal draw 2164 of `default_rng(42)`. Whatever
  used the first 2,164 draws (or the equivalent number of 64-bit words) is not identified. The
  screen tested 34 number sequences from the supplementary PDF against its whole index and
  matched only the three Table S4 blocks; the three tables of the article have no column long
  enough to test. Tables S5 and S6 print only group means and SDs, which cannot be replayed cell
  by cell.
- **The order of mice.** Nothing in the table explains why M03 and M14 are the two failures;
  in the recipe they are what `rng.choice(16, 2, replace=False)` returns at that point of the
  stream.

## Open checks

- The figures of the in vivo studies (Figures 3–6: n = 8 mice per group, n = 5 per group,
  n = 6–8 mice) were not checked against this stream; they are published as images, and the paper's
  per-mouse data are not public ("individual per-mouse tables are provided to the journal as
  source data at submission", Supplementary PDF, ELISA Validation — Mouse Plasma).
- Figures S1 (24 patches) and S2 (6 arrays × 20 needles) are per-item distributions that could
  use some of draws 0–2163; they were not digitised.
- No earlier version (preprint, thesis) of this work was searched for.

## Status

- Found with `rngdetect` version 0.6.1 (Europe PMC table screen, 2026-12-16).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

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

## Technical notes

- `np.random.default_rng(42)` is NumPy's `Generator` on the PCG64 bit generator.
  `rng.normal(loc, scale, n)` equals `loc + scale * rng.standard_normal(n)` bit for bit
  (`replay.py` asserts this for the first block), which is how the screen's kit writes it.
- "Draw k" counts standard-normal values from the seed. The ziggurat method takes one 64-bit
  word per value almost always, so `rng.standard_normal(2164)` reproduces the stream state at
  the start of the table whatever calls actually came first, as long as they consumed the same
  words.
- `rng.choice(16, 2, replace=False)` consumes words between the FPG_post block and the two
  replacement values; in a pure standard-normal stream those two values sit at draws 2230–2231
  (210 + 25·z), two positions after the end of FPG_post.
- The kit's note below that normal draws use "NumPy's legacy polar method, generated in pairs"
  describes `np.random.seed`/`RandomState`; it does not apply to `default_rng`, which uses the
  ziggurat method and produces one value at a time.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pharmaceutics-4002847-supplementary.pdf, page 9, Table S4 | `rng = np.random.default_rng(42)`, then `rng.normal(22.5, 1.8, 2179)` | — | 2164–2178 | 15 of 15 |
| F1B2 | pharmaceutics-4002847-supplementary.pdf, page 9, Table S4 | `rng = np.random.default_rng(42)`, then `rng.normal(105, 12, 2211)` | — | 2196–2210 | 15 of 15 |
| F1B3 | pharmaceutics-4002847-supplementary.pdf, page 9, Table S4 | `rng = np.random.default_rng(42)`, then `rng.normal(385, 46, 2227)` | — | 2215–2226 | 11 of 11 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table_s4.csv` | Table S4 transcribed from the supplementary PDF, page 9, with the paper's column names |
| `replay.py` | regenerates every cell with NumPy and compares it; writes `compare.csv`; exits non-zero on any mismatch |
| `compare.csv` | per mouse: published, generated (exact) and diff for each column |
| `checks.py` | generator-free checks: the summary line, the enrolment rule, weights against the Methods, precision |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This research was funded by the Vietnam Ministry of Science and Technology (MOST) for the financial support under project ĐTĐLCN.68/22."
