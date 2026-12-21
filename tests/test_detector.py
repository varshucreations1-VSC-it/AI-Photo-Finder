
import tempfile
import unittest
from pathlib import Path

from src.face_detection.detector import detect_faces


class TestFaceDetector(unittest.TestCase):

    def test_missing_image(self):
        with self.assertRaises(FileNotFoundError):
            detect_faces(
                "missing_photo.jpg",
                "missing_model.onnx"
            )

    def test_missing_model(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            image_path = Path(temp_dir) / "sample.jpg"
            image_path.touch()

            with self.assertRaises(FileNotFoundError):
                detect_faces(
                    str(image_path),
                    "missing_model.onnx"
                )


if __name__ == "__main__":
    unittest.main()
