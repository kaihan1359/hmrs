# Supporting Information files

Every file here is written by code: either directly by a notebook (`to_csv`) or by a script in
`scripts/` that reads a notebook's own output. Every result file appears in exactly one place.

## S1 Data — main experiments, both datasets

From `notebooks/executed/hmrs-google-maps-restaurant-reviews-t2028.ipynb` (Google Maps) and
`notebooks/executed/hmrs-yelp-2027.ipynb` (Yelp). Full precision, as written by `to_csv`.

| File (`S1_Data/<dataset>/`) | Contents | Cell |
|---|---|---|
| `<ds>_results_corrected.csv` | All methods (Random, MostPopular, CF, CB, TrustMF, VBPR, Sentiment-Aware RS, HMRS) under one protocol; HMRS = mean of seeds 42–46 | 13.d |
| `<ds>_runs_per_seed.csv` | HMRS, one row per seed (42–46), all metrics | 13.d |
| `<ds>_pareto_grid.csv` | (γ, η) grid, seed 42 (Figure 8). Google Maps: γ ∈ {0, .05, .1, .2, .5, 1} × η ∈ {0, .1, .2, .4, .8}; Yelp: γ ∈ {0, .5, 1} × the same η | 13.e |
| `<ds>_pareto_runs_per_seed.csv` | The same grid, one row per (seed, γ, η) | 13.e |
| `<ds>_table10_sensitivity.csv` | Sensitivity of λs, λv, γ, η, b_trust and m_tri around the operating point, seed 42. Multipliers: Google Maps 0.1×, 0.5×, 2×, 10×; Yelp 0.5×, 2× | 13.f |

## S2 Data — Google Maps replication run

A second, independent run of the whole Google Maps protocol (same code and seeds) together with
the modality/fusion ablation and its significance tests.

| File (`S2_Data/`) | Contents | Status |
|---|---|---|
All written by `notebooks/rerun/googlemaps_replication_rerun.ipynb` (Kaggle, 2026-12-07, GPU T4;
environment in `environment/googlemaps_replication_*`) or computed from its output by `scripts/`.

| File (`S2_Data/`) | Contents |
|---|---|
| `S2_results_corrected_google_maps.csv` | All methods, replication run (HMRS = mean of seeds 42–46) |
| `S2_runs_per_seed_google_maps.csv` | HMRS per seed, replication run |
| `S2_ablation_runs_google_maps.csv` | 5 variants × seeds 42–46, all metrics |
| `S2_ablation_summary_google_maps.csv` | Seed means and t-based 95 % CI (Table 13) |
| `S2_ablation_tests_google_maps.csv` | Wilcoxon signed-rank on per-user NDCG@10, Holm across 4 comparisons, pooled and per seed (Table 14) — `scripts/stats_wilcoxon_holm.py` |
| `S2_run_to_run_google_maps.csv` | First run (S1) vs replication (Table 15) — `scripts/compare_rerun.py` |
| `S2_gamma_eta_grid_google_maps.csv`, `S2_gamma_eta_runs_per_seed_google_maps.csv` | (γ, η) grid of the replication run, seed 42 |
| `S2_sensitivity_google_maps.csv` | Sensitivity sweep of the replication run, seed 42 |
| `per_user/google-maps_<method>_seed<k>.csv.gz` | Per-user NDCG@10 and Hit@10 for every method, variant and seed (`user_idx`, no raw ids) |

The original replication notebook was not archived and its per-user arrays were lost; the values
printed in the submitted manuscript (hand-transcribed) are kept in
`docs/history/S2_values_printed_in_manuscript/` and every difference is listed in
`docs/RERUN_DIFFERENCES_google_maps_2026-12-07.md`.

## S3 Data — Yelp ablation and computational cost

| File (`S3_Data/`) | Contents | Status |
|---|---|---|
| `S3_yelp_ablation_seed42_printed.csv` | Table 9 as run: 5 variants, **seed 42 only**, 4 decimals | parsed from printed output by `scripts/extract_printed_tables.py` |
| `S3_yelp_ablation_ttest_printed.csv` | The paired t-test Full HMRS vs HMRS-Concat printed with Table 9 | parsed from printed output |
| `S3_yelp_cost_printed.csv` | Table 11: train s/epoch, peak GPU, inference ms/user | parsed from printed output |
| `S3_yelp_ablation_runs.csv`, `S3_yelp_ablation_summary.csv`, `S3_yelp_ablation_tests.csv`, `S3_yelp_cost.csv`, `per_user/yelp_ablation_*.csv.gz` | 5-seed ablation, Wilcoxon + Holm, cost | after re-run (`notebooks/rerun/yelp_ablation_cost_rerun.ipynb`) |

The `*_printed.csv` files exist because cells 13.g/13.h ran in an interactive Kaggle session that
was never saved as a version, so the CSVs they wrote were lost. Only the printed tables survived
in the notebook.

## Known caveats (also stated in the manuscript)

1. In both ablations the fusion variant ("HMRS-Concat" / "Gate replaced by uniform averaging") is
   a **static equal-weight combination (1/3, 1/3, 1/3)** of the three branch outputs. It is the
   same object on both datasets. The earlier S2 note calling the Yelp variant a "learned
   concatenation" was wrong: see `_static_gate` in cell 13.g.
2. The pooled Wilcoxon test treats one user under different seeds as independent observations,
   which is anti-conservative. `stats_wilcoxon_holm.py` therefore also reports per-seed tests.
3. Seeds fix Python, NumPy and PyTorch. The original runs did not request deterministic CUDA
   kernels; the re-run notebooks do (`warn_only=True`). Table 15 measures the run-to-run spread.
