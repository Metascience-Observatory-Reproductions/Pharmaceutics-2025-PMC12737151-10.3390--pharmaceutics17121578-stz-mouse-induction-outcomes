"""Consistency checks on Supplementary Table S4 that need no random-number generator."""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'table_s4.csv', encoding='utf-8')))
ids = [r['Mouse_ID'] for r in rows]
bw_pre = np.array([float(r['BodyWeight_pre (g)']) for r in rows])
bw_post = np.array([float(r['BodyWeight_post (g)']) for r in rows])
fpg_pre = np.array([float(r['FPG_pre (mg·dL⁻¹)']) for r in rows])
fpg_post = np.array([float(r['FPG_post (mg·dL⁻¹)']) for r in rows])
succ = np.array([r['Induction_success'] == 'TRUE' for r in rows])

print('1. The summary line under Table S4 ("Summary: 14/16 success (87.5%). Successful FPG_post')
print('   mean ± SD = 382.1 ± 39.3 mg·dL⁻¹. Body weight change (pre–post) in successful mice =')
print('   1.23 ± 0.93 g.") recomputed from the 14 TRUE rows:')
print(f'   success: {succ.sum()}/{len(succ)} ({100 * succ.mean():.1f}%)')
fp = fpg_post[succ]
print(f'   FPG_post: mean {fp.mean():.2f}; SD with n divisor {fp.std(ddof=0):.2f}, '
      f'with n-1 divisor {fp.std(ddof=1):.2f}')
d = (bw_pre - bw_post)[succ]
print(f'   body weight change: mean {d.mean():.4f}; SD with n divisor {d.std(ddof=0):.3f}, '
      f'with n-1 divisor {d.std(ddof=1):.3f}')
print('   -> the printed SDs (39.3, 0.93) are the n-divisor (population) SDs, the default of')
print('      NumPy\'s np.std; the sample SDs would print as 40.8 and 0.97.')

rule = fpg_post > 300
print(f'\n2. Induction_success equals FPG_post > 300 mg·dL⁻¹ in {np.sum(rule == succ)} of {len(rows)} rows.')
print(f'   FALSE rows: {", ".join(i for i, s in zip(ids, succ) if not s)}, '
      f'FPG_post {", ".join(f"{v:.3f}" for v in fpg_post[~succ])}.')

lo = bw_pre < 23
print(f'\n3. Methods 2.2.8: mice "weighing 23–28 g at allocation". BodyWeight_pre lies in 23–28 g for '
      f'{np.sum((bw_pre >= 23) & (bw_pre <= 28))} of 16 mice;')
print(f'   {lo.sum()} are below 23 g ({", ".join(i for i, l in zip(ids, lo) if l)}; minimum '
      f'{bw_pre.min():.3f} g). Among the 14 TRUE mice, {np.sum(lo & succ)} are below 23 g.')
print(f'   BodyWeight_post lies in 23–28 g for {np.sum((bw_post >= 23) & (bw_post <= 28))} of 16 mice.')

cells = [r[c] for r in rows for c in ('BodyWeight_pre (g)', 'BodyWeight_post (g)',
                                       'FPG_pre (mg·dL⁻¹)', 'FPG_post (mg·dL⁻¹)')]
three = sum(len(c.split('.')[1]) == 3 for c in cells)
nz = sum(c[-1] != '0' for c in cells)
print(f'\n4. Precision: {three} of {len(cells)} numeric cells are printed with 3 decimals '
      f'({nz} end in a non-zero digit),')
print('   i.e. body weights to 0.001 g and glucose to 0.001 mg·dL⁻¹. The Supplementary Methods say FPG')
print('   "was measured seven days after the last STZ dose using a calibrated glucometer".')

ch = bw_pre - bw_post
print(f'\n5. Weight change (pre − post) over all 16 mice: {ch.min():.3f} to {ch.max():.3f} g; '
      f'{np.sum(ch < 0)} mice gain weight ({", ".join(i for i, c in zip(ids, ch) if c < 0)}).')
print(f'   FPG_pre: {fpg_pre.min():.3f}–{fpg_pre.max():.3f} mg·dL⁻¹ (mean {fpg_pre.mean():.2f}).')
