"""Reproducible, leakage-aware reimplementation of the archived NLP experiments."""
import argparse
from collections import Counter
import json
from pathlib import Path

import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import StackingClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, balanced_accuracy_score, f1_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split, StratifiedKFold
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
from sklearn.svm import LinearSVC


def vectorizer():
    return TfidfVectorizer(ngram_range=(1, 2))


def pipeline(model):
    return make_pipeline(vectorizer(), model)


def prepare_split(source, mode):
    if mode not in ('baseline', 'ensemble'):
        raise ValueError('Unknown evaluation mode')
    df = pd.read_csv(source, usecols=['comments', 'rate']).dropna()
    df['comments'] = df['comments'].astype(str).str.strip()
    df = df[df['comments'].ne('')].copy()
    numeric = pd.to_numeric(df['rate'], errors='coerce')
    df['label'] = df['rate'].astype(str).str.lower().str.strip()
    valid = numeric.between(1, 10)
    df.loc[valid, 'label'] = numeric[valid].ge(5).map({True: 'positive', False: 'negative'})
    df = df[df['label'].isin(['positive', 'negative'])].copy()
    # Group texts that yield the same raw unigram/bigram counts, even when
    # their spelling differs only by punctuation, case or one-character tokens.
    # This analyzer has no fitted vocabulary or IDF; no model is fit here.
    analyzer = vectorizer().build_analyzer()
    df['key'] = df['comments'].map(lambda text: tuple(sorted(Counter(analyzer(text)).items())))
    before = len(df)
    nonempty = df['key'].map(bool)
    empty = int((~nonempty).sum())
    df = df.loc[nonempty].copy()
    conflict = df.groupby('key')['label'].transform('nunique').gt(1)
    conflicting = int(conflict.sum())
    # Choose the representative deterministically regardless of CSV row order.
    df = df.loc[~conflict].sort_values(['comments', 'label']).drop_duplicates('key').sort_values('key')
    counts = df['label'].value_counts()
    if len(counts) != 2 or counts.min() < 5:
        raise ValueError('Need at least five distinct feature groups per sentiment class')
    train, val = train_test_split(df, test_size=.2, random_state=42, stratify=df['label'])
    if train['label'].nunique() != 2 or val['label'].nunique() != 2:
        raise ValueError('Both sentiment classes must occur in train and validation')
    if mode == 'ensemble' and train['label'].value_counts().min() < 5:
        raise ValueError('Stacking requires at least five training feature groups per class')
    if set(train['key']).intersection(val['key']):
        raise RuntimeError('Feature-equivalent text crossed the split')
    stats = {'mode': mode, 'usable_before_dedup': before, 'empty_feature_rows_removed': empty,
             'conflicting_rows_removed': conflicting,
             'equivalent_rows_removed': before-empty-conflicting-len(df), 'unique_rows': len(df),
             'train': len(train), 'validation': len(val),
             'validation_classes': val['label'].value_counts().to_dict(),
             'split_scope': 'raw unigram/bigram count equivalence; not near-duplicate or movie-group isolation'}
    return train, val, stats


def evaluate(source, mode):
    train, val, stats = prepare_split(source, mode)
    x_train, x_val, y_train, y_val = train['comments'], val['comments'], train['label'], val['label']
    models = {
        'majority': pipeline(DummyClassifier(strategy='most_frequent')),
        'naive_bayes': pipeline(MultinomialNB()),
        'logistic_regression': pipeline(LogisticRegression(max_iter=1000)),
        'linear_svm': pipeline(LinearSVC(random_state=42)),
    }
    if mode == 'ensemble':
        models['stacking'] = StackingClassifier(
            estimators=[('lr', pipeline(LogisticRegression(max_iter=1000))), ('nb', pipeline(MultinomialNB())), ('svm', pipeline(LinearSVC(random_state=42)))],
            final_estimator=LogisticRegression(max_iter=1000),
            cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42),
        )
    results = {}
    for name, model in models.items():
        model.fit(x_train, y_train)
        pred = model.predict(x_val)
        results[name] = {
            'accuracy': accuracy_score(y_val, pred),
            'balanced_accuracy': balanced_accuracy_score(y_val, pred),
            'macro_f1': f1_score(y_val, pred, average='macro'),
            'confusion_matrix': confusion_matrix(y_val, pred, labels=['negative', 'positive']).tolist(),
            'per_class': classification_report(y_val, pred, output_dict=True, zero_division=0),
        }
    return {**stats, 'models': results}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('--mode', choices=['baseline', 'ensemble'], default='baseline')
    args = parser.parse_args()
    print(json.dumps(evaluate(args.source, args.mode), indent=2))
