import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from main import TextTrainingPipeline


class TestSolution(unittest.TestCase):
    def test_pipeline_runs(self):
        data = [{"text": "Excellent performance from this pipeline", "label": 1}]
        output = io.StringIO()
        with patch("time.sleep"), redirect_stdout(output):
            TextTrainingPipeline(data).run_training_pipeline()
        self.assertIn("Final records in dataset memory loop:", output.getvalue())


if __name__ == "__main__":
    unittest.main()
