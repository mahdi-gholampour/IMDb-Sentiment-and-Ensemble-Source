# IMDb Sentiment Analysis and Text Classification Ensemble

[![Offline verification](https://github.com/mahdi-gholampour/IMDb-Sentiment-and-Ensemble-Source/actions/workflows/offline-verification.yml/badge.svg?branch=main)](https://github.com/mahdi-gholampour/IMDb-Sentiment-and-Ensemble-Source/actions/workflows/offline-verification.yml)

![Engineering evidence overview](assets/engineering-overview.svg)

**Python | Natural language processing | Experimental machine learning**

An experimental NLP project covering review collection, data preparation and baseline binary sentiment classification. The recovered collection contains 5,075 rows, with 4,910 rows after numeric-rating cleaning. Ratings of 5 or greater are treated as positive under the historical labeling rule; this is a rating-derived proxy rather than independently annotated sentiment.

## Engineering workflow

- `src/prepare_reviews.py` adapts the original numeric cleaning and sentiment-labeling steps.
- `src/evaluate.py` evaluates majority, Multinomial Naive Bayes, logistic regression and linear SVM baselines.
- The stratified validation split, raw unigram/bigram feature-equivalence deduplication and training-only TF-IDF address limited forms of leakage. This does not isolate movies or near-duplicates.

## Run the maintained evaluation

Python with the packages in `requirements.txt` is required. Provide an authorized local CSV with `comments` and `rate` (ratings or positive/negative labels). No review dataset is distributed.

```bash
python -m pip install -r requirements.txt
python src/evaluate.py data/reviews.csv --mode baseline
python -m unittest discover -s src -p "test_*.py" -v
```

## Prepare independently authorized input

Keep any authorized review corpus under `data/`, which is ignored by Git. Export review text to the `comments` column and ratings to `rate`. For numeric ratings, the original preparation script applies the historical threshold of 5:

```bash
python src/prepare_reviews.py data/raw-reviews.csv data/reviews.csv
python src/evaluate.py data/reviews.csv --mode baseline
python src/evaluate.py data/reviews.csv --mode ensemble
```

If your independent corpus already has positive/negative labels, place them directly in `rate` and skip the numeric preparation script. For the Stanford dataset, obtain the data from its official project page under the applicable terms. Its `pos` and `neg` directories supply these labels. Keep the provider's original partition if reporting its benchmark results. This repository's evaluator creates its own validation split. Do not copy raw reviews or provider archives into this repository.

## Historical validation results - December 3, 2026 (prior evaluator)

Recovered cleaned review corpus: 4,910 unique normalized texts, 3,928 training and 982 validation rows (796 positive, 186 negative). The two projects share a dataset and a maintained evaluation implementation.

| Model | Accuracy | Balanced accuracy | Macro F1 |
| --- | ---: | ---: | ---: |
| Majority | 81.06% | 50.00% | 44.77% |
| Naive Bayes | 81.06% | 50.00% | 44.77% |
| Logistic regression | 81.57% | 51.34% | 47.51% |
| Linear SVM | 86.66% | 68.08% | 72.13% |

The prior evaluator (blob `55133d0`) was rerun on the archived cleaned dataset and all reported metrics matched the previously recorded values to six decimal places. The repository smoke test also passed in the project owner's local macOS environment. See [verification](docs/reproducibility.md), [metrics](docs/validation-metrics.csv) and [aggregate results](docs/validation-results.json).

![Accuracy and macro-F1 by model](assets/validation.svg)

## Historical source

See [legacy source notes](legacy/README.md). Historical code is included for provenance, not as the supported execution path.

## Maintained split safeguards

The shared evaluator now removes feature-equivalent texts (including punctuation-only variants), conflicting label groups and texts with no unigram/bigram features before splitting, checks that feature groups do not cross the train/validation boundary, and reports class-size errors explicitly. The fixed analyzer has no fitted vocabulary or IDF. Both repositories retain the same evaluator; this is one shared method, not two independent results. Historical metrics above have not been regenerated using this revised split. Real movie grouping and broader near-duplicate analysis still require authorized source data and identifiers.

## Limitations

These are single-split validation results, not an independent test benchmark. The rating threshold is inherited from the original project; movie-level leakage, near-duplicate leakage, label validity, cross-domain robustness and real-world sentiment accuracy have not been established. The smoke test uses synthetic reviews, not the real validation corpus. No production service is claimed. The archived third-party review texts and source archives remain outside this public source release.

## Local verification shortcut

Run `make verify` after installing the dependencies described above. The overview summarizes recorded evidence; it does not certify new execution or production readiness.


## Original ensemble experiments

The root evaluator supports both `--mode baseline` and `--mode ensemble`. Both source projects contain the same evaluator and tests, included once here. The original ensemble notebooks remain separate under `legacy/`, with their [historical provenance](docs/ensemble-reproducibility.md) and [recorded metrics](docs/ensemble-validation-metrics.csv). The public source preserves the historical notebooks as research records. To run the maintained evaluator on the historical reviews, supply your own authorized local CSV in the format documented above. The [Stanford Large Movie Review Dataset](https://ai.stanford.edu/~amaas/data/sentiment/) is an independently sourced benchmark with a different corpus and split. Its files are excluded, and its results are not comparable to the recorded historical validation.

[Source and publication boundaries](SOURCE-PUBLICATION.md)
