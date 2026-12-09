import unittest
from engine import review

class TestAnalysis(unittest.TestCase):
    def test_sample_has_results(self):
        import json
        from pathlib import Path
        data=json.loads((Path(__file__).parents[1]/'sample.json').read_text(encoding='utf-8'))
        columns, rows=review(data)
        self.assertTrue(columns)
        self.assertTrue(rows)

    def test_invalid_input_is_rejected(self):
        with self.assertRaises(ValueError):
            review([{}])

    def test_rule_results_and_boundaries(self):
        import json
        from pathlib import Path
        columns, rows=review(json.loads((Path(__file__).parents[1]/'sample.json').read_text(encoding='utf-8')))
        self.assertEqual(rows[1][3], 'High')
        with self.assertRaises(ValueError): review([{'host':'lab','ports':[70000]}])

if __name__ == '__main__':
    unittest.main()
