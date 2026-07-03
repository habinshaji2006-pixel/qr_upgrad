# app.py

import base64
import io

import segno
import streamlit as st
from PIL import (
    Image,
    ImageEnhance,
    ImageFilter,
    ImageOps,
)

st.set_page_config(
    page_title="Advanced Image Studio + Universal QR Engine",
    page_icon="🎨",
    layout="wide",
)

st.title("🎨 Advanced Image Studio & 🔮 Universal QR Engine")
st.markdown(
    """
A unified production-ready Streamlit workspace containing:

- 🎨 Advanced Image Studio
- 🔮 Universal QR Engine

---
"""
)

# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:
    st.header("⚙️ Workspace")

    mode = st.radio(
        "Choose Module",
        [
            "🎨 Advanced Image Studio",
            "🔮 Universal QR Engine",
        ],
    )

    st.markdown("---")

    st.subheader("🎨 QR Styling")

    dark_color = st.color_picker(
        "QR Line Color",
        "#000000",
    )

    light_color = st.color_picker(
        "QR Background",
        "#FFFFFF",
    )

# ==========================================================
# IMAGE STUDIO
# ==========================================================

if mode == "🎨 Advanced Image Studio":

    st.header("🎨 Advanced Image Studio")

    uploaded = st.file_uploader(
        "Upload Image",
        type=["png", "jpg", "jpeg"],
    )

    if uploaded:

        try:

            image = Image.open(uploaded).convert("RGB")
            original = image.copy()

            st.markdown("## 🎛 Filter Controls")

            filter_name = st.selectbox(
                "Choose Filter",
                [
                    "Original",
                    "Black & White",
                    "Sepia Tone",
                    "Gaussian Blur",
                    "Contour Sketch",
                    "Vibrant Saturation",
                    "Retro Negative",
                    "Emboss Art",
                ],
            )

            st.markdown("---")
            st.markdown("## ✂ Crop")

            width, height = image.size

            c1, c2 = st.columns(2)

            with c1:
                left = st.number_input(
                    "Left",
                    0,
                    width,
                    0,
                )

                top = st.number_input(
                    "Top",
                    0,
                    height,
                    0,
                )

            with c2:
                right = st.number_input(
                    "Right",
                    1,
                    width,
                    width,
                )

                bottom = st.number_input(
                    "Bottom",
                    1,
                    height,
                    height,
                )

            st.markdown("---")
            st.markdown("## 📐 Resize")

            new_width = st.slider(
                "Width",
                50,
                3000,
                width,
            )

            new_height = st.slider(
                "Height",
                50,
                3000,
                height,
            )

            st.markdown("---")
            st.markdown("## 🗜 Compression")

            quality = st.slider(
                "JPEG Quality",
                1,
                100,
                90,
            )

            processed = image.copy()

            try:

                processed = processed.crop(
                    (
                        int(left),
                        int(top),
                        int(right),
                        int(bottom),
                    )
                )

            except Exception as e:
                st.warning(f"⚠ Crop Warning: {e}")

            try:

                processed = processed.resize(
                    (
                        int(new_width),
                        int(new_height),
                    )
                )

            except Exception as e:
                st.warning(f"⚠ Resize Warning: {e}")

            try:

                if filter_name == "Black & White":
                    processed = ImageOps.grayscale(processed).convert("RGB")

                elif filter_name == "Sepia Tone":

                    gray = ImageOps.grayscale(processed)

                    processed = ImageOps.colorize(
                        gray,
                        "#704214",
                        "#C0A080",
                    )

                elif filter_name == "Gaussian Blur":
                    processed = processed.filter(ImageFilter.GaussianBlur(radius=3))

                elif filter_name == "Contour Sketch":
                    processed = processed.filter(ImageFilter.CONTOUR)

                elif filter_name == "Vibrant Saturation":
                    processed = ImageEnhance.Color(processed).enhance(2.3)

                elif filter_name == "Retro Negative":
                    processed = ImageOps.invert(processed)

                elif filter_name == "Emboss Art":
                    processed = processed.filter(ImageFilter.EMBOSS)

            except Exception as e:
                st.warning(f"⚠ Filter Warning: {e}")

            col1, col2 = st.columns(2)

            with col1:
                st.subheader("Original")
                st.image(original, use_container_width=True)

            with col2:
                st.subheader("Modified")
                st.image(processed, use_container_width=True)

            try:

                output = io.BytesIO()

                processed.save(
                    output,
                    format="JPEG",
                    quality=quality,
                    optimize=True,
                )

                output.seek(0)

                compressed_size = len(output.getvalue()) / 1024

                st.success(
                    f"Compressed Size : {compressed_size:.2f} KB"
                )

                st.download_button(
                    "⬇ Download Image",
                    output.getvalue(),
                    "edited_image.jpg",
                    "image/jpeg",
                )

            except Exception as e:
                st.warning(f"⚠ Export Warning: {e}")

        except Exception as e:
            st.warning(f"⚠ Unable to process image: {e}")

# ==========================================================
# QR ENGINE
# ==========================================================

else:

    st.header("🔮 Universal QR Engine")

    qr_mode = st.tabs(
        [
            "📝 Text to QR",
            "🌐 Link to QR",
            "🖼 Image to QR",
        ]
    )

    # ------------------------------------------------------

    with qr_mode[0]:

        st.subheader("Text to QR")

        text = st.text_area(
            "Enter Text",
            height=220,
        )

        if st.button("Generate Text QR"):

            if text.strip():

                try:

                    qr = segno.make(text)

                    buf = io.BytesIO()

                    qr.save(
                        buf,
                        kind="png",
                        scale=8,
                        dark=dark_color,
                        light=light_color,
                    )

                    st.image(buf.getvalue())

                    st.download_button(
                        "Download QR",
                        buf.getvalue(),
                        "text_qr.png",
                        "image/png",
                    )

                except Exception as e:
                    st.warning(f"⚠ QR Generation Warning: {e}")

    # ------------------------------------------------------

    with qr_mode[1]:

        st.subheader("Link to QR")

        url = st.text_input(
            "Website URL",
            placeholder="https://example.com",
        )

        if st.button("Generate Link QR"):

            if url.strip():

                try:

                    qr = segno.make(url)

                    buf = io.BytesIO()

                    qr.save(
                        buf,
                        kind="png",
                        scale=8,
                        dark=dark_color,
                        light=light_color,
                    )

                    st.image(buf.getvalue())

                    st.download_button(
                        "Download QR",
                        buf.getvalue(),
                        "url_qr.png",
                        "image/png",
                    )

                except Exception as e:
                    st.warning(f"⚠ QR Generation Warning: {e}")

    # ------------------------------------------------------

    with qr_mode[2]:

        st.subheader("Convert Image to QR")

        img = st.file_uploader(
            "Upload Image",
            type=["png", "jpg", "jpeg"],
            key="qrimage",
        )

        if img:

            if st.button("Generate Image QR"):

                try:

                    binary = img.read()

                    encoded = base64.b64encode(binary).decode("utf-8")

                    mime = "image/png"

                    if img.type:
                        mime = img.type

                    uri = f"data:{mime};base64,{encoded}"

                    st.success(
                        f"Encoded Payload Length: {len(uri):,} characters"
                    )

                    qr = segno.make(uri)

                    buf = io.BytesIO()

                    qr.save(
                        buf,
                        kind="png",
                        scale=4,
                        dark=dark_color,
                        light=light_color,
                    )

                    st.image(buf.getvalue())

                    with st.expander("Preview Encoded Payload"):
                        st.code(uri[:3000])

                    st.download_button(
                        "Download QR",
                        buf.getvalue(),
                        "image_qr.png",
                        "image/png",
                    )

                except Exception as e:
                    st.warning(f"⚠ Image Encoding Warning: {e}")
