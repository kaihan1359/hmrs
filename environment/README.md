# environment/

Filled by the re-run: cell **R0** of every notebook in `notebooks/rerun/` writes

* `<notebook>_env.json` — Python, CUDA/cuDNN, GPU, Kaggle Docker image, key package versions, determinism settings
* `<notebook>_pip_freeze.txt` — full `pip freeze` of the Kaggle session
* `<notebook>_done.txt` — UTC time the run finished (written by cell RZ)

`scripts/compare_rerun.py --install` copies them here. Until then this folder is empty: the
runs behind the current manuscript numbers did not log package versions (Python 3.10.13 for
Google Maps, 3.11.13 for Yelp, from the notebook metadata).
