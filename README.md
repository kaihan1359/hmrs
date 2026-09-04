# HMRS — Hybrid Multi-Stakeholder Recommender System

Experimental notebooks, result tables, and figures accompanying the HMRS paper.

## Repository structure

```
notebooks/    Jupyter notebooks reproducing the experiments (with outputs)
results/      Result tables in CSV, per dataset
figures/      Figure 8 (Pareto front), PNG + vector PDF
```

## Datasets

| Dataset | Notebook |
|---|---|
| Google Maps Restaurant Reviews | `notebooks/hmrs-google-maps-restaurant-reviews-t2028.ipynb` |
| Yelp | `notebooks/hmrs-yelp-2027.ipynb`, `notebooks/hmrs-yelp-2028.ipynb` |

Raw datasets are **not** included in this repository. See the notebooks for the
expected input paths and the paper for dataset sources.

## Result files

For each dataset (`google-maps`, `yelp`):

| File | Contents |
|---|---|
| `*_results_corrected.csv` | Main comparison table — Random, MostPopular, CF, CB, TrustMF, VBPR, Sentiment-Aware RS, and HMRS (proposed) |
| `*_runs_per_seed.csv` | Per-seed runs for variance / significance analysis |
| `*_pareto_grid.csv` | Grid sweep over `gamma` (fairness) and `eta` (popularity debias) |
| `*_pareto_runs_per_seed.csv` | Per-seed runs for the Pareto grid |
| `*_table10_sensitivity.csv` | Sensitivity analysis for `lambda_s`, `lambda_v`, `gamma`, `eta`, `b_trust`, `m_tri` |

Reported metrics: Precision@K, Recall@K, HitRate@K, NDCG@K, Coverage, Diversity,
Novelty, ExposureGini, DPD, EOD.

## Reproducing

```bash
pip install -r requirements.txt
jupyter lab notebooks/
```

## Citation

<!-- Add the BibTeX entry once the paper is published. -->

## License

<!-- Add a license (e.g. MIT for code, CC-BY-4.0 for data/figures). -->
