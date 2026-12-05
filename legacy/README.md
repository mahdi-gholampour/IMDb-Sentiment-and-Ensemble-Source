# Historical source - not the current runnable pipeline

The original archive contains the Selenium collection script, numeric-rating cleaning, NLTK-based preprocessing, binary rating labeling and a model-comparison notebook. The historical source files are preserved in `legacy/`; the scraper has only its commented local browser-profile path removed and the notebook outputs and metadata were stripped. The current scraper selectors, browser setup, network collection behavior and preprocessing dependency compatibility have **not** been verified. The notebook fitted its vectorizer before splitting and is not the recommended evaluation path. Raw third-party reviews are deliberately excluded.

Archive: `NLP(1).zip`.

- `legacy/DataSet.py` from `dataset/DataSet.py`
- `legacy/clean.py` from `first_phase/codes/clean.py`
- `legacy/preprocess.py` from `first_phase/codes/main.py`
- `legacy/one_zero.py` from `first_phase/codes/one_zero.py`
- `legacy/model.ipynb` from `second_phase/model.ipynb`

## Ensemble notebooks

`ensemble-learning.ipynb` and `ensemble-learning-hstacking.ipynb` preserve the original count, TF-IDF, PCA, LightGBM, XGBoost and stacking experiment code. Outputs and execution metadata were removed in the private source import. The notebooks use historical Kaggle paths and include full-dataset vectorizer fitting before the split. Historical results are separate from the maintained evaluator.
