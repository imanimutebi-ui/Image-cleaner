from __future__ import annotations

from io import BytesIO

import streamlit as st
from PIL import Image, UnidentifiedImageError

from image_processor import CANVAS_PRESETS, clean_image, image_to_jpeg


st.set_page_config(
    page_title="Studio White · Image Cleaner",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600&display=swap');
    :root { --ink: #20231f; --muted: #777b74; --line: #e9e9e4; --accent: #476b53; }
    .stApp { background: #fafaf8; color: var(--ink); }
    [data-testid="stSidebar"] { background: #f2f2ed; border-right: 1px solid var(--line); }
    h1, h2, h3 { font-family: 'Playfair Display', Georgia, serif !important; color: var(--ink); }
    p, label, button, [data-testid="stCaptionContainer"] { font-family: 'DM Sans', sans-serif; }
    .eyebrow { color: var(--accent); font: 700 11px 'DM Sans',sans-serif; letter-spacing: .18em; text-transform: uppercase; }
    .hero { font: 500 42px/1.12 'Playfair Display',Georgia,serif; margin: 8px 0 10px; }
    .subtle { color: var(--muted); font: 15px/1.6 'DM Sans',sans-serif; }
    .panel { border: 1px solid var(--line); border-radius: 14px; background: white; padding: 18px 20px; }
    div[data-testid="stFileUploader"] { border-radius: 12px; }
    div.stButton > button[kind="primary"], div.stDownloadButton > button {
      background: var(--accent); border: 0; border-radius: 9px; color: white;
      font-weight: 600; min-height: 44px;
    }
    div.stButton > button[kind="primary"]:hover, div.stDownloadButton > button:hover {
      background: #365540; color: white; border: 0;
    }
    .status { color: var(--muted); font-size: 13px; padding-top: 8px; }
    footer { visibility: hidden; }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown('<div class="eyebrow">YOUR STUDIO</div>', unsafe_allow_html=True)
    st.markdown("## ✦ Studio White")
    st.caption("A cleaner, brighter look for every image.")
    st.divider()
    st.markdown("### Canvas")
    preset = st.selectbox("Output format", list(CANVAS_PRESETS))
    subject_scale = st.slider(
        "Subject size", min_value=0.55, max_value=1.0, value=0.86, step=0.01,
        help="Adjust how much of the canvas the subject fills.",
    )
    vertical_position = st.slider(
        "Vertical placement", min_value=0.0, max_value=1.0, value=0.48, step=0.01,
        help="Move the centered subject up or down.",
    )
    st.divider()
    st.markdown("### Light & tone")
    brightness = st.slider("Brightness", 0.8, 1.5, 1.12, 0.01)
    contrast = st.slider("Contrast", 0.8, 1.3, 1.04, 0.01)
    st.caption("Your images are processed in this app and aren't stored.")

st.markdown('<div class="eyebrow">IMAGE CLEANER · SIMPLE, STUDIO-READY</div>', unsafe_allow_html=True)
st.markdown('<div class="hero">A fresh start for<br>every photo.</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtle">Remove distracting backgrounds, refine the lighting, '
    'and create a beautifully aligned studio-white image.</div>',
    unsafe_allow_html=True,
)
st.write("")

upload = st.file_uploader(
    "Choose an image to get started",
    type=["jpg", "jpeg", "png", "webp"],
    help="JPG, PNG, or WebP · Up to 20 MB",
)

if upload is not None:
    if upload.size > 20 * 1024 * 1024:
        st.error("This image is larger than 20 MB. Please choose a smaller file.")
        st.stop()
    try:
        original = Image.open(BytesIO(upload.getvalue()))
        original.verify()
        original = Image.open(BytesIO(upload.getvalue()))
        original.load()
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        st.error("We couldn't open that image. Please try a valid JPG, PNG, or WebP file.")
        st.stop()

    with st.spinner("Preparing your studio image…"):
        try:
            result = clean_image(
                original,
                preset=preset,
                brightness=brightness,
                contrast=contrast,
                subject_scale=subject_scale,
                vertical_position=vertical_position,
            )
        except Exception as error:
            st.error(f"Image cleanup couldn't be completed: {error}")
            st.stop()

    st.write("")
    st.markdown("### Your preview")
    before, after = st.columns(2, gap="large")
    with before:
        st.markdown("**ORIGINAL**")
        st.image(original, use_container_width=True)
    with after:
        st.markdown("**STUDIO WHITE**")
        st.image(result, use_container_width=True)
    st.write("")
    download_col, note_col = st.columns([1, 2], vertical_alignment="center")
    with download_col:
        st.download_button(
            "↓  Download finished image",
            data=image_to_jpeg(result),
            file_name=f"{upload.name.rsplit('.', 1)[0]}-studio.jpg",
            mime="image/jpeg",
            use_container_width=True,
            type="primary",
        )
    with note_col:
        width, height = result.size
        st.markdown(
            f'<div class="status">Ready to download · {width:,} × {height:,} px · JPEG</div>',
            unsafe_allow_html=True,
        )
else:
    st.write("")
    st.info("Upload a photo above to see your original and cleaned result side by side.")
    st.caption("Tip: a clear, well-lit photo with the subject in focus gives the best result.")
