
import argparse
from pathlib import Path

import cv2


def select_face(
    image_path,
    model_path,
    output_path="output/selected_reference.jpg"
):
    image_path = Path(image_path)
    model_path = Path(model_path)
    output_path = Path(output_path)

    if not image_path.is_file():
        raise FileNotFoundError("Input photograph not found.")

    if not model_path.is_file():
        raise FileNotFoundError("YuNet model not found.")

    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError("Unable to read photograph.")

    height, width = image.shape[:2]

    detector = cv2.FaceDetectorYN.create(
        str(model_path),
        "",
        (width, height),
        0.8,
        0.3,
        5000
    )

    _, faces = detector.detect(image)

    if faces is None or len(faces) == 0:
        raise ValueError("No faces detected.")

    display = image.copy()

    for index, face in enumerate(faces, start=1):
        x, y, w, h = face[:4].astype(int)

        cv2.rectangle(
            display,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            display,
            str(index),
            (x, max(25, y - 8)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )

    window_name = "AI Photo Finder - Select Face"

    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, 1200, 800)
    cv2.imshow(window_name, display)

    print("\nDetected faces:", len(faces))

    for index, face in enumerate(faces, start=1):
        print(f"Face {index}: confidence {face[-1]:.3f}")

    print("\nEnter the face number to select.")
    print("Press ESC in the image window to cancel.")

    while True:
        key = cv2.waitKey(100)

        if key == 27:
            cv2.destroyAllWindows()
            return None

        if key in [10, 13]:
            try:
                choice = int(input("Select face number: "))

                if 1 <= choice <= len(faces):
                    break

                print("Invalid face number.")

            except ValueError:
                print("Please enter a valid number.")

    selected = faces[choice - 1]

    aligned_x = max(0, int(selected[0]))
    aligned_y = max(0, int(selected[1]))
    aligned_w = int(selected[2])
    aligned_h = int(selected[3])

    padding_x = int(aligned_w * 0.25)
    padding_y = int(aligned_h * 0.25)

    left = max(0, aligned_x - padding_x)
    top = max(0, aligned_y - padding_y)
    right = min(width, aligned_x + aligned_w + padding_x)
    bottom = min(height, aligned_y + aligned_h + padding_y)

    crop = image[top:bottom, left:right]

    output_path.parent.mkdir(parents=True, exist_ok=True)

    if not cv2.imwrite(str(output_path), crop):
        raise IOError("Unable to save selected face.")

    cv2.destroyAllWindows()

    print("Selected face saved:", output_path)

    return str(output_path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("--image", required=True)
    parser.add_argument(
        "--model",
        default="models/face_detection_yunet_2023mar.onnx"
    )
    parser.add_argument(
        "--output",
        default="output/selected_reference.jpg"
    )

    args = parser.parse_args()

    select_face(args.image, args.model, args.output)
