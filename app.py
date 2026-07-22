import streamlit as st

from utils.hf_image import generate_image
from utils.save_image import save_image

st.set_page_config(
    page_title="AI Image Generator",
    page_icon="🎨"
)

st.title("🎨 AI Image Generator")

prompt = st.text_area(
    "Enter Prompt",
    placeholder="Example: A lion riding a bike in New York"
)

if st.button("Generate Image"):

    if prompt.strip() == "":
        st.warning("Please enter a prompt.")
        st.stop()

    with st.spinner("Generating Image..."):

        image = generate_image(prompt)

    st.image(image)

    path = save_image(image)

    st.success(f"Image saved to:\n{path}")