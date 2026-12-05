# Reproduction and owner-reported software test

Date: 2026-12-03

The project owner cloned the existing GitHub repository and ran `python -m unittest discover -s src -p "test_*.py" -v` on macOS. The single test exercises baseline and ensemble subtests using generated fictional reviews. Result: 1/1 passed in 0.076 seconds. Evidence: owner-supplied terminal output. It does not evaluate real-world classification accuracy.

## Archived-data reproduction in the review environment

- Exact committed `src/evaluate.py` Git blob SHA: `55133d04fcf2d51c75f0b1e2882d00830afe297e` (verified using `git hash-object`).
- Input archive: `NLP(1).zip`, member `first_phase/codes/cleaned_dataset.csv`.
- Input SHA-256: `4ab6356ab1e1c4eba82a71c7d7466c5cf937842124292886ab5923ca2138af28`.
- Environment: Python 3.13.5, pandas 2.2.3, scikit-learn 1.8.0.
- Mode: `ensemble`; stratified 80/20 split with random state 42.
- Output: [aggregate metrics](validation-results.json); all metrics match the existing `docs/validation-metrics.csv` to six decimal places.
- The input review text is not included in the repository. No independent holdout, movie-group split, or near-duplicate check is claimed.

If you have the authorized original archive, extract the member locally into an ignored `data/` directory, then run `python src/evaluate.py data/reviews.csv --mode ensemble`. The historical notebooks were not rerun.

## Maintained evaluator correction

The previous archived-data result applies only to blob `55133d04fcf2d51c75f0b1e2882d00830afe297e`. The updated shared evaluator groups identical raw unigram/bigram count vectors before the split, including punctuation/case and ignored one-character token variants, drops empty-feature and conflicting-label groups, and explicitly checks split disjointness and sufficient class groups. It uses no learned vocabulary or IDF until model fitting. Synthetic tests cover row-order invariance and invalid small datasets. The real archived corpus was not rerun with the changed split; the historical CSV/JSON are not current-model performance claims. Near-duplicate, movie-group, domain and label-validity issues remain open.
