
import json
import os
import html
from pathlib import Path


def create_couple_gallery(
    results_file="output/couple_results.json",
    output_file="output/couple_gallery.html"
):
    with open(results_file, "r", encoding="utf-8") as file:
        results = json.load(file)

    cards = []

    for item in results:
        photo = item["photo"]
        bride = item.get("bride_found", False)
        groom = item.get("groom_found", False)

        if bride and groom:
            status = "Bride and Groom"
        elif bride:
            status = "Bride"
        elif groom:
            status = "Groom"
        else:
            status = "Unmatched"

        safe_photo = html.escape(
            Path(photo).resolve().as_uri(),
            quote=True
        )

        cards.append(f"""
        <div class="card">
            <img src="{safe_photo}" alt="Wedding photograph">
            <h3>{html.escape(status)}</h3>
            <p>Bride: {"Found" if bride else "Not found"}</p>
            <p>Groom: {"Found" if groom else "Not found"}</p>
            <small>{html.escape(photo)}</small>
        </div>
        """)

    page = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>AI Photo Finder - Couple Gallery</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f2f2f2;
                padding: 25px;
            }}
            h1 {{ text-align: center; }}
            .gallery {{
                display: grid;
                grid-template-columns:
                    repeat(auto-fit, minmax(250px, 1fr));
                gap: 20px;
            }}
            .card {{
                background: white;
                padding: 12px;
                border-radius: 10px;
                overflow-wrap: anywhere;
            }}
            img {{
                width: 100%;
                height: 220px;
                object-fit: cover;
                border-radius: 8px;
            }}
        </style>
    </head>
    <body>
        <h1>AI Photo Finder - Wedding Couple Gallery</h1>
        <div class="gallery">
            {"".join(cards)}
        </div>
    </body>
    </html>
    """

    os.makedirs(os.path.dirname(output_file) or ".", exist_ok=True)

    with open(output_file, "w", encoding="utf-8") as file:
        file.write(page)

    print(f"Gallery created: {output_file}")


if __name__ == "__main__":
    create_couple_gallery()
