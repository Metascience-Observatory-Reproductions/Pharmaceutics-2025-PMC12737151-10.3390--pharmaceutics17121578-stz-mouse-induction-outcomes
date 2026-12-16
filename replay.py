"""Regenerate Supplementary Table S4 ("STZ Diabetes Induction Outcomes per Animal") with NumPy.

One stream: np.random.default_rng(42) (PCG64), drawn in order. Writes compare.csv
(published, generated = exact generator output, diff = published - generated) and exits
non-zero unless every numeric cell equals the generated value rounded to the printed
3 decimals and every Induction_success cell equals FPG_post > 300.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 16                       # mice M01-M16
SKIP = 2164                  # standard-normal draws 0-2163 come before this table (not identified)

rng = np.random.default_rng(42)
rng.standard_normal(SKIP)                                  # draws 0-2163
bw_pre = rng.normal(22.5, 1.8, N)                          # draws 2164-2179: BodyWeight_pre (g)
bw_loss = rng.normal(1.3, 0.8, N)                          # draws 2180-2195: weight change (g)
bw_post = bw_pre - bw_loss                                 # BodyWeight_post (g), from unrounded values
fpg_pre = rng.normal(105, 12, N)                           # draws 2196-2211: FPG_pre (mg/dL)
fpg_post = rng.normal(385, 46, N)                          # draws 2212-2227: FPG_post (mg/dL)
fpg_post_main = fpg_post.copy()
failed = rng.choice(N, 2, replace=False)                   # two mice picked: indices 2 and 13 (M03, M14)
fpg_post[failed] = rng.normal(210, 25, 2)                  # their FPG_post replaced
success = fpg_post > 300                                   # Induction_success: FPG > 300 mg/dL

# The kit's per-block replay uses loc + scale * standard_normal; check Generator.normal is the same.
chk = np.random.default_rng(42).standard_normal(SKIP + 4 * N)
assert np.array_equal(bw_pre, 22.5 + 1.8 * chk[SKIP:SKIP + N])

COLS = [('BodyWeight_pre (g)', bw_pre, 'BodyWeight_pre'),
        ('BodyWeight_post (g)', bw_post, 'BodyWeight_post'),
        ('FPG_pre (mg·dL⁻¹)', fpg_pre, 'FPG_pre'),
        ('FPG_post (mg·dL⁻¹)', fpg_post, 'FPG_post')]

rows = list(csv.DictReader(open(HERE / 'table_s4.csv', encoding='utf-8')))
assert len(rows) == N
out, ok, n = [], {}, {}
for i, r in enumerate(rows):
    rec = {'Mouse_ID': r['Mouse_ID']}
    for col, gen, short in COLS:
        pub_text = r[col]
        g = float(gen[i])
        good = f'{g:.3f}' == pub_text
        ok[short] = ok.get(short, 0) + good
        n[short] = n.get(short, 0) + 1
        d = float(pub_text) - g
        rec[f'{short}_published'] = pub_text
        rec[f'{short}_generated'] = repr(g)
        rec[f'{short}_diff'] = '0' if d == 0 else f'{d:.2e}'
    gen_s = 'TRUE' if success[i] else 'FALSE'
    ok['success'] = ok.get('success', 0) + (gen_s == r['Induction_success'])
    n['success'] = n.get('success', 0) + 1
    rec['Induction_success_published'] = r['Induction_success']
    rec['Induction_success_generated'] = gen_s
    rec['Induction_success_diff'] = ''
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print('Supplementary Table S4, np.random.default_rng(42):')
for col, _, short in COLS:
    print(f'  {col:22s} {ok[short]:2d} of {n[short]} cells reproduced')
print(f'  {"Induction_success":22s} {ok["success"]:2d} of {n["success"]} cells reproduced (FPG_post > 300)')
print(f'  mice replaced by rng.choice(16, 2, replace=False): '
      f'{", ".join(rows[j]["Mouse_ID"] for j in sorted(failed))}')
print(f'  their FPG_post before replacement would have been: '
      f'{", ".join(f"{fpg_post_main[j]:.3f}" for j in sorted(failed))}')
alt = np.round(bw_pre, 3) - bw_loss                       # BodyWeight_post from the rounded BodyWeight_pre
alt_ok = sum(f'{g:.3f}' == r['BodyWeight_post (g)'] for g, r in zip(alt, rows))
print(f'  (BodyWeight_post from the rounded BodyWeight_pre instead: {alt_ok} of {N})')
num_ok = sum(ok[s] for _, _, s in COLS)
num_n = sum(n[s] for _, _, s in COLS)
total_ok, total_n = num_ok + ok['success'], num_n + n['success']
print(f'\n{total_ok} of {total_n} cells reproduced ({num_ok} of {num_n} numeric, '
      f'{ok["success"]} of {n["success"]} TRUE/FALSE).')
sys.exit(0 if total_ok == total_n else 1)
