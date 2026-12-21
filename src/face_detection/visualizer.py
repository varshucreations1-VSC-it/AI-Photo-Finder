
import cv2
from pathlib import Path


def visualize_faces(image_path, detection_results, output_path):
    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError("Unable to read input image.")

    for face in detection_results["faces"]:
        x = int(face["x"])
        y = int(face["y"])
        w = int(face["width"])
        h = int(face["height"])
        confidence = face["confidence"]

        cv2.rectangle(
            image,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            image,
            f"Face: {confidence:.2f}",
            (x, max(20, y - 10)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if not cv2.imwrite(str(output_path), image):
        raise IOError("Unable to save output image.")

    return str(output_path)


if __name__ == "__main__":
    from detector import detect_faces

    image_path = "test_images/sample.jpg"
    model_path = "models/face_detection_yunet_2023mar.onnx"

    results = detect_faces(image_path, model_path)

    output = visualize_faces(
        image_path,
        results,
        "output/detected_faces.jpg"
    )

    print("Detection result saved:", output)
    print("Faces detected:", results["face_count"])
