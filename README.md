# Studio White — Image Cleaner

A polished Streamlit app for turning uploaded photos into bright, centered images on a clean white studio background.

## Features

- Removes the original background and places the subject on studio white.
- Corrects image orientation and centers the subject on a portrait or square canvas.
- Adjustable subject scale, vertical placement, brightness, and contrast.
- Light and dark appearance modes.
- Confirms the uploaded image, then generates on demand with a button.
- Side-by-side original and finished previews with a downloadable JPEG.
- Processes images locally in the app; uploads are not saved.

## Run locally

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

The background-removal model is downloaded by `rembg` the first time cleanup runs.

## Run tests

```bash
python -m unittest discover -s tests
```

## Deploy

Deploy this repository as a Streamlit app with `app.py` as the entry point. Install dependencies from `requirements.txt`.
