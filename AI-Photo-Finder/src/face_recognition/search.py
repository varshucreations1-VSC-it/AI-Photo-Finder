
import argparse
import json
from pathlib import Path

import cv2


SUPPORTED_FORMATS = {
    ".jpg", ".jpeg", ".png", ".webp", ".bmp"
}


def load_models(detector_model, recognition_model):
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

    return detector, recognizer


def detect_all_faces(image_path, detector, recognizer):
    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError(f"Cannot read image: {image_path}")

    height, width = image.shape[:2]
    detector.setInputSize((width, height))

    _, faces = detector.detect(image)

    results = []

    if faces is None:
        return results

    for index, face in enumerate(faces, start=1):
        aligned_face = recognizer.alignCrop(image, face)
        feature = recognizer.feature(aligned_face)

        results.append({
            "face_number": index,
            "feature": feature
        })

    return results


def search_photos(
    reference_photo,
    photo_folder,
    detector_model,
    recognition_model,
    threshold=0.363
):
    reference = Path(reference_photo)
    folder = Path(photo_folder)

    if not reference.is_file():
        raise FileNotFoundError("Reference photograph not found.")

    if not folder.is_dir():
        raise NotADirectoryError("Photo collection folder not found.")

    detector, recognizer = load_models(
        detector_model,
        recognition_model
    )

    reference_faces = detect_all_faces(
        reference,
        detector,
        recognizer
    )

    if not reference_faces:
        raise ValueError("No face found in reference photograph.")

    # Use the first detected reference face.
    reference_feature = reference_faces[0]["feature"]

    photos = sorted(
        path for path in folder.rglob("*")
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_FORMATS
        and path.resolve() != reference.resolve()
    )

    matches = []
    errors = []
    no_face_images = 0

    for photo in photos:
        try:
            detected_faces = detect_all_faces(
                photo,
                detector,
                recognizer
            )

            if not detected_faces:
                no_face_images += 1
                continue

            face_scores = []

            for face in detected_faces:
                score = recognizer.match(
                    reference_feature,
                    face["feature"],
                    cv2.FaceRecognizerSF_FR_COSINE
                )

                face_scores.append({
                    "face_number": face["face_number"],
                    "similarity": round(float(score), 4)
                })

            best_match = max(
                face_scores,
                key=lambda item: item["similarity"]
            )

            if best_match["similarity"] >= threshold:
                matches.append({
                    "photo": str(photo),
                    "total_faces": len(detected_faces),
                    "matched_face": best_match["face_number"],
                    "similarity": best_match["similarity"]
                })

        except (ValueError, OSError, cv2.error) as error:
            errors.append({
                "photo": str(photo),
                "error": str(error)
            })

    matches.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    return {
        "reference_photo": str(reference),
        "threshold": threshold,
        "photos_checked": len(photos),
        "no_face_images": no_face_images,
        "matches_found": len(matches),
        "matches": matches,
        "errors": errors
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Multi-face AI photo search"
    )

    parser.add_argument("--reference", required=True)
    parser.add_argument("--folder", required=True)
    parser.add_argument("--threshold", type=float, default=0.363)

    args = parser.parse_args()

    result = search_photos(
        args.reference,
        args.folder,
        "models/face_detection_yunet_2023mar.onnx",
        "models/face_recognition_sface_2021dec.onnx",
        args.threshold
    )

    print(json.dumps(result, indent=4))
