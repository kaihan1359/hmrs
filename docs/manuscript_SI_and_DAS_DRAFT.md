# Draft manuscript text: Supporting Information captions and Data Availability

Written to match this repository as it is now. It has **not** yet been reconciled with the
wording in `AUDIT_fa.md` or with the current manuscript (neither was available when this was
drafted). Items in [brackets] must be filled in after the re-run and the Zenodo release. Do not
replace any table values until `RERUN_DIFFERENCES.md` has been reviewed.

Release history (for the cover letter / response to reviewers): the repository already has tags
v1.0.0, 1.0.1 and v1.0.3. The DOI 10.5281/zenodo.22306260 currently in the submission is
**v1.0.1** ("Manuscript submission snapshot", 4 Sep 2026, CC BY 4.0), and Zenodo already marks a
newer version. That DOI must be replaced by the version DOI of the new release, which contains
the S1–S3 structure described below.

---

## Data Availability Statement

The Yelp Open Dataset is available from Yelp at https://www.yelp.com/dataset under the Yelp
Dataset User Agreement. The experiments used the copy distributed on Kaggle as "Yelp Complete
Open Dataset 04.2024" (https://www.kaggle.com/datasets/adamamer2001/yelp-complete-open-dataset-2024).
The Google Maps Restaurant Reviews dataset is available at
https://www.kaggle.com/datasets/denizbilginn/google-maps-restaurant-reviews (database under the
Open Database Licence; contents © original authors). The authors did not hold any special access
privileges. The Yelp Dataset User Agreement (Section 4(A) and 4(D)) does not allow the data to be
redistributed, and the Google Maps review texts and photos remain the property of their authors.
Neither dataset is therefore included in the repository. A script that downloads both datasets is
provided instead. All code, executed notebooks and result files supporting the findings are
available at https://github.com/kaihan1359/hmrs (release [v1.1.0], archived at
https://doi.org/[new Zenodo version DOI, minted automatically when the v1.1.0 release is published]).

---

## S1 Data. Main experiments on Google Maps and Yelp.

ZIP/folder `S1_Data`. For each dataset: the comparison of all methods under one evaluation
protocol (HMRS averaged over seeds 42–46), HMRS results per seed, the (γ, η) grid underlying
Fig 8 (seed 42, aggregated and per seed), and the hyperparameter sensitivity analysis of Table 10
(seed 42). All files were written by the notebooks in `notebooks/executed/`.

## S2 Data. Google Maps replication run, ablation and significance tests.

ZIP/folder `S2_Data`. An independent rerun of the full Google Maps protocol with identical code
and seeds 42–46 [run date]. Contents: per-seed results and summary of the five-variant
modality/fusion ablation (Table 13); paired Wilcoxon signed-rank tests on per-user NDCG@10 with
Holm correction across the four comparisons, pooled over seeds and per seed (Table 14); first run
versus replication run (Table 15); the (γ, η) grid of the replication run; and per-user NDCG@10
and Hit@10 for every method, variant and seed (users identified by evaluation order only). The
fusion variant combines the three branches with fixed equal weights (1/3, 1/3, 1/3).

## S3 Data. Yelp ablation and computational cost.

ZIP/folder `S3_Data`. Per-seed results (seeds 42–46), summary and Wilcoxon–Holm tests of the
five-variant ablation of Table 9; per-user NDCG@10 and Hit@10 arrays; and the computational cost
measurements of Table 11 [hardware]. The fusion variant is the same fixed equal-weight combination
used in S2.
[If the re-run is not done: "Table 9 was obtained with seed 42 only; the values, the paired t-test
reported with them, and Table 11 were parsed from the printed output of the executed notebook
because the corresponding CSV files were not retained."]
