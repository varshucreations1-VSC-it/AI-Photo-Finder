
# AI Photo Finder - User Guide

## 1. Introduction

AI Photo Finder is an open-source AI-powered
photo search project.

It helps photographers find photographs
containing a selected person's face.

## 2. Current Features

- Face detection using OpenCV YuNet.
- Face recognition using OpenCV SFace.
- Face matching between photographs.
- Multi-face photograph search.
- Manual face selection.
- Bride and groom reference profiles.
- Couple photograph search.
- HTML photograph gallery.
- Couple search statistics.

## 3. Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Photo-Finder
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 4. Model Setup

Download the OpenCV YuNet and SFace
ONNX models separately.

Place them in the local models folder.

Do not upload model files if excluded
by the repository's .gitignore.

## 5. Bride and Groom Search

Place the selected reference images locally:

- profiles/bride/bride_reference.jpg
- profiles/groom/groom_reference.jpg

Run:

```bash
python src/face_recognition/couple_search.py
```

## 6. Generate Gallery

Run:

```bash
python src/face_recognition/couple_gallery.py
```

Open:

```text
output/couple_gallery.html
```

## 7. Search Statistics

Run:

```bash
python src/face_recognition/couple_statistics.py
```

## 8. Automated Tests

Run:

```bash
python -m unittest discover -s tests -v
```

## 9. Privacy and Security

- Use photographs only with appropriate permission.
- Keep reference face images private.
- Never commit customer photographs.
- Never publish biometric face embeddings.
- Protect generated galleries and search results.
- Provide appropriate access controls and deletion options
  before deploying a customer-facing service.

## 10. Project Status

AI Photo Finder is under active development.

Features and interfaces may change as the project evolves.
