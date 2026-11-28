from pathlib import Path

import streamlit as st


st.set_page_config(page_title="My profile", page_icon="💙", layout="centered")

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #0b5ed7 0%, #75b8ff 100%);
    }
    .block-container {
        max-width: 760px;
        padding-top: 4rem;
        padding-bottom: 4rem;
    }
    h1, h2, p, a {
        color: #12345a;
    }
    .profile-card {
        background: #ffffff;
        border-radius: 24px;
        padding: 2rem;
        box-shadow: 0 16px 48px rgba(0, 29, 74, 0.22);
    }
    .profile-label {
        color: #3978bd;
        font-size: 0.9rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }
    .stImage img {
        border-radius: 50%;
        border: 5px solid #e7f2ff;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.container():
    st.markdown('<div class="profile-card">', unsafe_allow_html=True)
    photo_path = Path(__file__).with_name("berns.jpg")
    image_column, details_column = st.columns([1, 2], vertical_alignment="center")

    with image_column:
        if photo_path.is_file():
            st.image(str(photo_path), caption="", use_container_width=True)
        else:
            st.error(f"Profile picture not found: {photo_path.name}")

    with details_column:
        st.markdown('<div class="profile-label">My profile</div>', unsafe_allow_html=True)
        st.title("SHEILAH MAREH BERNAL")
        st.subheader("19 years old")
        st.markdown(
            "[sheilahmarehbernal@gmail.com](mailto:sheilahmarehbernal@gmail.com)"
        )

    st.markdown("</div>", unsafe_allow_html=True)
