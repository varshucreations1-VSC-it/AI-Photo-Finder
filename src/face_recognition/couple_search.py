
import os
import cv2
import json
from pathlib import Path

from matcher import load_models, extract_face_feature


def cosine_similarity(feature1, feature2):
    return float(
        feature1.flatten() @ feature2.flatten()
        / (
            (feature1.flatten() @ feature1.flatten()) ** 0.5
            * (feature2.flatten() @ feature2.flatten()) ** 0.5
        )
    )


def load_reference(image_path, detector, recognizer):
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Reference image not found: {image_path}")

    return extract_face_feature(image_path, detector, recognizer)


def search_couple(
    photo_folder,
    bride_reference,
    groom_reference,
    output_file="output/couple_results.json",
    threshold=0.363
):
    detector, recognizer = load_models()

    bride_feature = load_reference(
        bride_reference, detector, recognizer
    )

    groom_feature = load_reference(
        groom_reference, detector, recognizer
    )

    results = []

    for root, _, files in os.walk(photo_folder):
        for filename in files:

            if not filename.lower().endswith(
                (".jpg", ".jpeg", ".png", ".webp")
            ):
                continue

            image_path = os.path.join(root, filename)

            image = cv2.imread(image_path)

            if image is None:
                continue

            height, width = image.shape[:2]

            detector.setInputSize((width, height))
            _, faces = detector.detect(image)

            if faces is None:
                continue

            bride_found = False
            groom_found = False

            for face in faces:

                x, y, w, h = face[:4].astype(int)

                x1 = max(0, x)
                y1 = max(0, y)
                x2 = min(width, x + w)
                y2 = min(height, y + h)

                if x2 <= x1 or y2 <= y1:
                    continue

                crop = image[y1:y2, x1:x2]

                if crop.size == 0:
                    continue

                feature = recognizer.feature(
                    recognizer.alignCrop(image, face)
                )

                bride_score = cosine_similarity(
                    feature, bride_feature
                )

                groom_score = cosine_similarity(
                    feature, groom_feature
                )

                if bride_score >= threshold:
                    bride_found = True

                if groom_score >= threshold:
                    groom_found = True

            if bride_found or groom_found:
                results.append({
                    "photo": image_path,
                    "bride_found": bride_found,
                    "groom_found": groom_found
                })

    os.makedirs(os.path.dirname(output_file) or ".", exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    print(f"Search completed. {len(results)} photos found.")
    print(f"Results saved to: {output_file}")

    return results


if __name__ == "__main__":

    search_couple(
        photo_folder="test_images",
        bride_reference="profiles/bride/bride_reference.jpg",
        groom_reference="profiles/groom/groom_reference.jpg"
    )
