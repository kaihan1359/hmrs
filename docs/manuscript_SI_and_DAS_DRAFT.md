# Manuscript text: Supporting Information and Data Availability (revised against the current manuscript)

Source of the "current" text: the SI and Data Availability paragraphs of the revised manuscript as sent
on 2026-12-06. Items in [brackets] are filled in after the Google Maps / Yelp re-runs and the Zenodo
release. Do not replace any table values until `RERUN_DIFFERENCES.md` has been reviewed.

The journal request being answered: "the authors should publicly release all datasets used in the
study, the complete source code, and all algorithms in executable form."

---

## What changes and why

| Item | Current text | Problem | Revised |
|---|---|---|---|
| S1 | per-seed runs, two-parameter grid, sensitivity, both datasets | fine, but Tables 6–7 / Table 16 are announced in S3 instead | S1 also holds the all-method comparison; Yelp files live **only** here |
| S2 | GM replication; "per-user NDCG@10 arrays … archived with the code" | the arrays were lost; the claim is not true for v1.0.x | true after the re-run (files in `S2_Data/per_user/`) |
| S3 | Yelp grid (Table 16), per-seed Yelp runs, Tables 6–7, Yelp sensitivity | same files as S1 → duplication; Tables 9 and 11 appear in no S file | S3 = Yelp ablation (Table 9) + cost (Table 11) |
| Data | Yelp via Kaggle mirror only | PLOS requires the original source and access conditions | Yelp primary source + reason it is not redistributed |
| DOI | 10.5281/zenodo.22307836 | snapshot predates S1–S3 | [version DOI of release v1.1.0] |

---

## Supporting information (revised)

**S1 Data. Main experiments on both datasets.** Comma-separated files, one folder per dataset
(Google Maps, Yelp), written by the executed notebooks: the corrected all-method comparison
(Tables 4–5 for Google Maps, Tables 6–7 for Yelp; HMRS averaged over seeds 42–46), the per-seed
HMRS results, the complete (γ, η) grid at full precision (Fig 8; Table 16 for Yelp), and the
hyperparameter sensitivity sweep (Table 10).

**S2 Data. Replication run on Google Maps.** Comma-separated files from an independent rerun of the
full Google Maps protocol with identical code and seeds: the per-seed results and summary of the
five-variant modality and fusion ablation (Table 13), the Holm-corrected Wilcoxon signed-rank tests
on per-user NDCG@10, pooled over seeds and per seed (Table 14), the run-to-run comparison (Table 15),
and the per-user NDCG@10 and Hit@10 arrays underlying the tests (users identified by evaluation
position only).

**S3 Data. Yelp ablation and computational cost.** Comma-separated files containing the per-seed
results, summary and Holm-corrected Wilcoxon tests of the five-variant Yelp ablation (Table 9), the
per-user NDCG@10 and Hit@10 arrays, and the computational cost measurements (Table 11).
[If the Yelp re-run is not done before resubmission, replace with: "Table 9 was obtained with seed 42
only; Tables 9 and 11 and the paired t-test reported with Table 9 were parsed from the printed output
of the executed notebook, because the corresponding CSV files were not retained."]

In both ablations the fusion variant combines the three branch outputs with fixed equal weights
(1/3, 1/3, 1/3).

---

## Data Availability Statement (revised)

The Yelp Open Dataset is available from Yelp at https://www.yelp.com/dataset under the Yelp Dataset
User Agreement; the experiments used the copy distributed on Kaggle as "Yelp Complete Open Dataset
04.2024" (https://www.kaggle.com/datasets/adamamer2001/yelp-complete-open-dataset-2024). The Google
Maps Restaurant Reviews dataset is available at
https://www.kaggle.com/datasets/denizbilginn/google-maps-restaurant-reviews (database under the Open
Database Licence; contents © original authors). The authors had no special access privileges. Because
the Yelp Dataset User Agreement (Sections 4(A) and 4(D)) prohibits redistribution, and the Google Maps
review texts and photos remain the property of their authors, the raw data are not redistributed;
the repository provides a script that downloads both datasets from these sources. The complete source
code, all notebooks in executable form (as executed, with their outputs, and re-run copies), and all
result files underlying the tables and figures are available at https://github.com/kaihan1359/hmrs
(release [v1.1.0], archived at https://doi.org/[10.5281/zenodo.NEW]).

---

## Response to the reviewer (draft paragraph)

> We thank the reviewer for this request. The complete source code and all algorithms are now released
> in executable form at https://github.com/kaihan1359/hmrs (release [v1.1.0], DOI [ ]): the notebooks
> exactly as executed for the manuscript, with their outputs; re-run copies that log the software
> environment, request deterministic GPU kernels and save the per-user metrics; and scripts that
> download the data, recompute the significance tests and compare a re-run with the published values.
> `MANIFEST.csv` maps every table and figure to the notebook cell and the result file that produced it.
> Both datasets are public and are cited at their sources in the Data Availability Statement. We do not
> redistribute them: the Yelp Dataset User Agreement (Sections 4(A) and 4(D)) prohibits redistribution
> of the data, and the Google Maps review texts and photos remain the property of their authors.
> `scripts/download_data.py` retrieves both datasets in the layout the notebooks expect.
