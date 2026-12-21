
import argparse
import html
from pathlib import Path


def create_gallery(
    thumbnail_folder,
    output_file="output/face_gallery.html"
):
    thumbnail_folder = Path(thumbnail_folder)
    output_file = Path(output_file)

    if not thumbnail_folder.is_dir():
        raise NotADirectoryError("Thumbnail folder not found.")

    images = sorted(
        path for path in thumbnail_folder.iterdir()
        if path.is_file()
        and path.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
    )

    cards = []

    for index, image in enumerate(images, start=1):
        filename = html.escape(image.name)
        image_url = html.escape(image.resolve().as_uri(), quote=True)

        cards.append(f"""
        <article class="card">
            <img src="{image_url}" alt="{filename}">
            <h3>Face {index:03d}</h3>
            <p>{filename}</p>
        </article>
        """)

    gallery_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>AI Photo Finder - Face Gallery</title>
<style>
body {{
    font-family: Arial, sans-serif;
    background: #f4f5f7;
    margin: 0;
    padding: 25px;
}}
h1 {{
    text-align: center;
}}
.gallery {{
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
    gap: 20px;
}}
.card {{
    background: white;
    padding: 12px;
    border-radius: 10px;
    text-align: center;
    box-shadow: 0 2px 8px rgba(0,0,0,.08);
}}
.card img {{
    width: 100%;
    height: 180px;
    object-fit: cover;
    border-radius: 8px;
}}
.card p {{
    font-size: 12px;
    overflow-wrap: anywhere;
}}
</style>
</head>
<body>
<h1>AI Photo Finder - Face Gallery</h1>
<p style="text-align:center">Total detected faces: {len(images)}</p>
<div class="gallery">
{''.join(cards)}
</div>
</body>
</html>
"""

    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(gallery_html, encoding="utf-8")

    return output_file


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--folder",
        default="output/face_thumbnails"
    )

    parser.add_argument(
        "--output",
        default="output/face_gallery.html"
    )

    args = parser.parse_args()

    result = create_gallery(args.folder, args.output)

    print("Face gallery created:", result)

