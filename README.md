# HMRS — Multi-source Recommender System Based on Sentiment Analysis, Social Trust and Visual Features

Code, notebooks and Supporting Information for the PLOS ONE manuscript *"Designing a
Multi-source Recommender System Based on Sentiment Analysis, Social Trust, and Visual Features"*.

**No raw data are included.** See [`docs/DATA.md`](docs/DATA.md) for sources and licences.
[`MANIFEST.csv`](MANIFEST.csv) maps every paper table and figure to the notebook cell that
produced it, the file in this repository, and that file's provenance and status.
[`CHECKLIST.md`](CHECKLIST.md) gives the same information per item.

## Layout

```
notebooks/executed/   the notebooks exactly as run for the manuscript, with their outputs
notebooks/rerun/      re-run copies (env log, deterministic kernels, per-user arrays) — built by scripts/build_rerun_notebooks.py
supporting_information/
    S1_Data/          main experiments, Google Maps + Yelp (written by the notebooks)
    S2_Data/          Google Maps replication run, ablation, Wilcoxon + Holm, run-to-run
    S3_Data/          Yelp ablation (Table 9) and computational cost (Table 11)
figures/              (γ, η) Pareto figures, both datasets; figures/revised/: Figs 8, 11, 13 of the revised manuscript
scripts/              download, statistics, extraction, comparison
environment/          pip freeze + versions of each re-run (filled by the re-run)
docs/                 data sources and licences; earlier notes kept for the record
```

## 1. Get the data

On Kaggle (recommended: the notebooks expect `/kaggle/input/...`), open a notebook and use **Add Input**:

* `adamamer2001/yelp-complete-open-dataset-2024` (Kaggle copy of <https://www.yelp.com/dataset>)
* `denizbilginn/google-maps-restaurant-reviews`

Locally:

```bash
pip install -r requirements.txt
kaggle auth login                    # or export KAGGLE_API_TOKEN=...
python scripts/download_data.py --dest data/
# then set CFG.DATA_ROOT in the notebook to data/<dataset-folder>/
```

## 2. Reproduce each table

All notebooks need a GPU (original runs: Kaggle P100; re-runs: Kaggle T4). Always run them with **Save Version → Save & Run All
(Commit)**: outputs written in an interactive session are lost when the session ends.

| Paper item | Run | Produces |
|---|---|---|
| Tables 4–5 (Google Maps main), Figure 8 (GM), Table 10 (GM) | `notebooks/executed/hmrs-google-maps-restaurant-reviews-t2028.ipynb`, cells 13.a–13.f | `results_corrected.csv`, `hmrs_runs_per_seed.csv`, `pareto_*.csv`, `table10_sensitivity.csv`, `Figure_8_Pareto.*` → `S1_Data/google-maps/`, `figures/` |
| Tables 6–7 (Yelp main), Table 16 + Figure 8 (Yelp grid), Table 10 (Yelp) | `notebooks/executed/hmrs-yelp-2027.ipynb`, cells 13.a–13.f (~6.5 GPU-h) | same names → `S1_Data/yelp/`, `figures/` |
| Table 9 (Yelp ablation), Table 11 (cost) | `notebooks/rerun/yelp_ablation_cost_rerun.ipynb` (~8 GPU-h, one session), or the chain `yelp_ablation_part1_rerun.ipynb` → `part2` → `part3` (each part attaches the previous part's output; Kaggle sessions are limited to 9 h) | `si_out/S3_Data/*`, `si_out/per_user/yelp_*` → `S3_Data/` (installed 2026-12-09) |
| Tables 13–15 (Google Maps replication, Wilcoxon + Holm, run-to-run) | `notebooks/rerun/googlemaps_replication_rerun.ipynb` (< 1 GPU-h) | `si_out/S2_Data/*`, `si_out/per_user/google-maps_*` |

After a re-run, download the `si_out/` folder from the version's **Output** tab and run

```bash
python scripts/compare_rerun.py --si-out path/to/si_out            # computes Wilcoxon/Holm + run-to-run, writes RERUN_DIFFERENCES.md
python scripts/compare_rerun.py --si-out path/to/si_out --install  # only after reviewing the differences
```

Statistics alone: `python scripts/stats_wilcoxon_holm.py --help`.
Revised-manuscript Figs 8, 11 and 13: `python scripts/make_revised_figures.py . figures/revised`.
Values parsed from printed notebook output (Table 9/11 interim files): `python scripts/extract_printed_tables.py`.
Rebuild the re-run notebooks from the executed ones: `python scripts/build_rerun_notebooks.py`.

## 3. Determinism

Seeds 42–46 fix Python, NumPy and PyTorch. The original runs did not request deterministic CUDA
kernels and logged no package versions, so a re-run can differ in the 3rd–4th decimal. On Google Maps
(147 evaluable test users) the difference can be larger: Table 15 reports it. The re-run notebooks set
`torch.use_deterministic_algorithms(True, warn_only=True)`, `cudnn.deterministic=True` and
`CUBLAS_WORKSPACE_CONFIG=:4096:8`, and write the full environment to `environment/`.

## Citation

<!-- Add the BibTeX entry and the Zenodo DOI of release v1.1.0 once it is minted. -->

## Licence

Code and notebooks: MIT (`LICENSE`). Result files and figures: CC BY 4.0 (`LICENSE-DATA.md`). The datasets are not covered (see `docs/DATA.md`).
