import streamlit as st
from generator import generate
import io



st.title("AI Image Generator (Text to Image)")
st.markdown(
    "This application generates images from text using Hugging Face Stable Diffusion."
)

prompt = st.text_input(
    "Enter a prompt for the image:",
    key="image_prompt"
)

if st.button("Generate Image"):
    if not prompt.strip():
        st.warning("Please enter a prompt")
    else:
        with st.spinner("Generating image..."):
            try:
                image = generate(
                    prompt
                )

                st.image(image, caption="Generated Image", use_container_width=True)

                # Download option
                buf = io.BytesIO()
                image.save(buf, format="PNG")

                st.download_button(
                    label="Download Image",
                    data=buf.getvalue(),
                    file_name="generated_image.png",
                    mime="image/png"
                )

            except Exception:
                st.error("Generation failed. Check HF_TOKEN, network and model access.")
