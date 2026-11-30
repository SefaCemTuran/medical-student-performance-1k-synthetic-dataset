import hashlib
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from Generator.generate_dataset import generate_dataset


class DatasetTests(unittest.TestCase):
    def test_shape_and_schema(self):
        df = generate_dataset()
        self.assertEqual(df.shape, (1000, 7))
        self.assertEqual(df.columns[-1], "final_exam_score")
        self.assertFalse(df.isna().any().any())

    def test_exact_original_file(self):
        expected = (ROOT / "Datasets" / "medical_student_performance.csv").read_bytes()
        actual = generate_dataset().to_csv(index=False, lineterminator="\r\n").encode("utf-8")
        self.assertEqual(hashlib.md5(actual).hexdigest(), hashlib.md5(expected).hexdigest())
        self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
