import unittest
from check_files import demo, compare
from pathlib import Path
from check_transfer import score, example

class TestTools(unittest.TestCase):
    def test_files(self):
        self.assertTrue(demo()['pass'])
        self.assertEqual(compare(Path(__file__),Path(__file__))['status'],'incomplete')
    def test_answers(self):
        key, answers = example()
        self.assertEqual(score(key, answers)['mismatched_fields']['exception'],['decision','source'])
        answers[2].update(decision='stop', source='L3')
        self.assertEqual(score(key,answers)['status'],'match')
        with self.assertRaises(ValueError):
            score(key,answers[:2])
