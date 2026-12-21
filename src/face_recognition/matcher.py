
import cv2
from pathlib import Path


def get_largest_face(image, detector):
    height, width = image.shape[:2]
    detector.setInputSize((width, height))

    _, faces = detector.detect(image)

    if faces is None or len(faces) == 0:
        raise ValueError("No face detected in photograph.")

    # Select the largest detected face
    return max(faces, key=lambda face: face[2] * face[3])


def extract_face_feature(image_path, detector, recognizer):
    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError(f"Cannot read image: {image_path}")

    face = get_largest_face(image, detector)

    aligned_face = recognizer.alignCrop(image, face)
    feature = recognizer.feature(aligned_face)

    return feature


def compare_faces(
    photo1,
    photo2,
    detector_model,
    recognition_model
):
    detector = cv2.FaceDetectorYN.create(
        str(detector_model),
        "",
        (320, 320),
        0.8,
        0.3,
        5000
    )

    recognizer = cv2.FaceRecognizerSF.create(
        str(recognition_model),
        ""
    )

    feature1 = extract_face_feature(
        photo1, detector, recognizer
    )

    feature2 = extract_face_feature(
        photo2, detector, recognizer
    )

    similarity = recognizer.match(
        feature1,
        feature2,
        cv2.FaceRecognizerSF_FR_COSINE
    )

    return float(similarity)


if __name__ == "__main__":
    score = compare_faces(
        "test_images/sample.jpg",
        "test_images/sample2.jpg",
        "models/face_detection_yunet_2023mar.onnx",
        "models/face_recognition_sface_2021dec.onnx"
    )

    print(f"Face similarity score: {score:.4f}")

