import tempfile
import unittest
from pathlib import Path

import pandas as pd
from evaluate import evaluate, prepare_split


class EvaluationTest(unittest.TestCase):
    def test_baseline_and_ensemble(self):
        rows = [(f'wonderful acting enjoyable story positive number sample{i}', 8) for i in range(40)]
        rows += [(f'boring acting terrible story negative number sample{i}', 2) for i in range(40)]
        rows += [(rows[0][0].upper()+'!!!', 8), ('ambiguous review!', 8), ('AMBIGUOUS REVIEW', 2), ('!', 8)]
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / 'reviews.csv'
            pd.DataFrame(rows, columns=['comments', 'rate']).to_csv(source, index=False)
            for mode in ('baseline', 'ensemble'):
                with self.subTest(mode=mode):
                    result = evaluate(source, mode)
                    self.assertEqual(result['unique_rows'], 80)
                    self.assertEqual(result['conflicting_rows_removed'], 2)
                    self.assertEqual(result['empty_feature_rows_removed'], 1)
                    self.assertEqual(result['equivalent_rows_removed'], 1)
                    self.assertEqual(result['train'] + result['validation'], 80)
                    self.assertEqual(result['validation_classes'], {'positive': 8, 'negative': 8})
                    self.assertEqual('stacking' in result['models'], mode == 'ensemble')
                    for metrics in result['models'].values():
                        self.assertTrue(0 <= metrics['macro_f1'] <= 1)
                        self.assertEqual(sum(map(sum, metrics['confusion_matrix'])), 16)

    def test_feature_groups_split_and_order_independence(self):
        rows = [(f'positive review tag{i}',8) for i in range(20)]
        rows += [(f'negative review tag{i}',2) for i in range(20)]
        rows += [('POSITIVE REVIEW TAG0!!!',8), ('negative review tag0 ?',2)]
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / 'reviews.csv'
            df = pd.DataFrame(rows,columns=['comments','rate'])
            df.to_csv(source,index=False)
            train,val,stats=prepare_split(source,'baseline')
            self.assertFalse(set(train['key']) & set(val['key']))
            self.assertEqual(stats['equivalent_rows_removed'],2)
            df.iloc[::-1].to_csv(source,index=False)
            again_train,again_val,again_stats=prepare_split(source,'baseline')
            self.assertEqual(list(train['comments']),list(again_train['comments']))
            self.assertEqual(list(val['comments']),list(again_val['comments']))
            self.assertEqual(stats,again_stats)

    def test_insufficient_groups_report_clear_error(self):
        with tempfile.TemporaryDirectory() as folder:
            source=Path(folder)/'reviews.csv'
            pd.DataFrame([('good film',8),('bad film',2)],columns=['comments','rate']).to_csv(source,index=False)
            with self.assertRaisesRegex(ValueError,'distinct feature groups'):
                prepare_split(source,'baseline')


if __name__ == '__main__':
    unittest.main()
