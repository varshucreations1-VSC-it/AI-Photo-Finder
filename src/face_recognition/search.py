
import argparse
import json
from pathlib import Path

from src.face_recognition.matcher import compare_faces


SUPPORTED_FORMATS = {
    ".jpg", ".jpeg", ".png", ".webp", ".bmp"
}


def search_photos(
    reference_photo,
    photo_folder,
    detector_model,
    recognition_model,
    threshold=0.363
):
    folder = Path(photo_folder)

    if not folder.is_dir():
        raise NotADirectoryError(f"Folder not found: {folder}")

    reference = Path(reference_photo)

    if not reference.is_file():
        raise FileNotFoundError(f"Reference photo not found: {reference}")

    matches = []
    errors = []

    photos = sorted(
        path for path in folder.rglob("*")
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_FORMATS
        and path.resolve() != reference.resolve()
    )

    for photo in photos:
        try:
            score = compare_faces(
                reference,
                photo,
                detector_model,
                recognition_model
            )

            result = {
                "photo": str(photo),
                "similarity": round(score, 4)
            }

            if score >= threshold:
                matches.append(result)

        except (ValueError, OSError) as error:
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
        "matches_found": len(matches),
        "matches": matches,
        "errors": errors
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Search photographs using face similarity"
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
