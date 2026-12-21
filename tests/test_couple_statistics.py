
import unittest
import json
import tempfile
import os
import io
from contextlib import redirect_stdout

from src.face_recognition.couple_statistics import generate_statistics


class TestCoupleStatistics(unittest.TestCase):

    def test_statistics_calculation(self):

        sample_results = [
            {"photo": "photo1.jpg", "bride_found": True, "groom_found": False},
            {"photo": "photo2.jpg", "bride_found": False, "groom_found": True},
            {"photo": "photo3.jpg", "bride_found": True, "groom_found": True},
        ]

        with tempfile.TemporaryDirectory() as temp_dir:

            results_file = os.path.join(
                temp_dir, "results.json"
            )

            with open(results_file, "w", encoding="utf-8") as file:
                json.dump(sample_results, file)

            output = io.StringIO()

            with redirect_stdout(output):
                generate_statistics(results_file)

            result = output.getvalue()

            self.assertIn("Total matching photographs: 3", result)
            self.assertIn("Bride only: 1", result)
            self.assertIn("Groom only: 1", result)
            self.assertIn("Both bride and groom: 1", result)


if __name__ == "__main__":
    unittest.main()
