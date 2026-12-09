"""Redraw Figs 8, 11 and 13 of the revised manuscript from supporting_information/.

Usage: python scripts/make_revised_figures.py . figures/revised
"""
import sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

repo, out = sys.argv[1], sys.argv[2]
SI = repo + '/supporting_information/'
BLUE, ORANGE, GREY = '#0072B2', '#D55E00', '#808080'
plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 10, 'axes.spines.top': False,
                     'axes.spines.right': False, 'svg.fonttype': 'path'})
ORDER = ['Full HMRS', '- sentiment', '- visual', '- trust', 'HMRS-Concat']
LABELS = ['Full HMRS', '− sentiment', '− visual', '− trust', 'uniform averaging']
COLORS = [BLUE, GREY, GREY, GREY, ORANGE]


def ablation(summary_csv, note, name, ymax=None):
    s = pd.read_csv(summary_csv, index_col=0).loc[ORDER]
    fig, axes = plt.subplots(1, 2, figsize=(6.72, 3.05))
    for ax, m, title in zip(axes, ['NDCG@K', 'HitRate@K'], ['(a) NDCG@10', '(b) HitRate@10']):
        ax.bar(range(5), s[m + '_mean'], yerr=s[m + '_ci95'], color=COLORS, width=0.6, capsize=4,
               error_kw=dict(lw=1, ecolor='#222222'), zorder=2)
        ax.axhline(s.loc['Full HMRS', m + '_mean'], ls='--', lw=1.2, color=ORANGE, zorder=3)
        ax.set_xticks(range(5)); ax.set_xticklabels(LABELS, rotation=18, ha='right', fontsize=8.5)
        ax.set_ylabel(title[4:]); ax.set_title(title, loc='left', fontsize=11)
        ax.grid(axis='y', color='#dddddd', lw=0.7, zorder=0); ax.set_ylim(bottom=0)
    fig.text(0.99, 0.005, note, ha='right', va='bottom', fontsize=7.5, color='#888888')
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    for ext in ('png', 'svg'):
        fig.savefig(f'{out}/{name}.{ext}', dpi=192)
    plt.close(fig)


ablation(SI + 'S3_Data/S3_yelp_ablation_summary.csv',
         'Yelp, seeds 42–46, mean ± 95 % CI. The wide "− visual" interval comes from one anomalous run (seed 45).',
         'fig08_yelp_ablation')
ablation(SI + 'S2_Data/S2_ablation_summary_google_maps.csv',
         'Google Maps, seeds 42–46, mean ± 95 % CI. No variant differs from the full model after Holm correction.',
         'fig11_gm_ablation')

c = pd.read_csv(SI + 'S3_Data/S3_yelp_cost.csv').set_index('Method').loc[['SA-RS', 'CF', 'TrustMF', 'VBPR', 'HMRS (Proposed)']]
names = ['SA-RS', 'CF', 'TrustMF', 'VBPR', 'HMRS']
cols = [BLUE] * 4 + [ORANGE]
fig, axes = plt.subplots(1, 2, figsize=(6.72, 2.86))
for ax, col, title, yl in zip(axes, ['Train / epoch (s)', 'Inference / user (ms)'],
                              ['(a) Training time per epoch', '(b) Inference latency per user'], ['Seconds', 'Milliseconds']):
    v = c[col].astype(float).values
    ax.bar(range(5), v, color=cols, width=0.6, zorder=2)
    for i, x in enumerate(v):
        ax.text(i, x + max(v) * 0.015, '< 0.1' if x < 0.05 else f'{x:.1f}', ha='center', va='bottom', fontsize=8.5)
    ax.set_xticks(range(5)); ax.set_xticklabels(names)
    ax.set_ylabel(yl); ax.set_title(title, loc='left', fontsize=11)
    ax.set_ylim(0, max(v) * 1.15); ax.grid(axis='y', color='#dddddd', lw=0.7, zorder=0)
gb = float(c.loc['HMRS (Proposed)', 'Peak GPU (GB)'])
fig.text(0.99, 0.005, f'Yelp, 14,129 users, NVIDIA T4. The proposed model runs on the GPU ({gb:.2f} GB peak); '
         'every baseline runs on CPU. One epoch.', ha='right', va='bottom', fontsize=7.5, color='#888888')
fig.tight_layout(rect=(0, 0.04, 1, 1))
for ext in ('png', 'svg'):
    fig.savefig(f'{out}/fig13_cost.{ext}', dpi=192)
print('ok')
