import streamlit as st
from transformers import pipeline
import base64

st.set_page_config(page_title="AI Content Generator", layout="wide")

st.title("🧠 AI Content Generator")
st.write("Generate text based on your prompt using a lightweight transformer model.")

@st.cache_resource
def load_model():
    return pipeline('text-generation', model='distilgpt2')

generator = load_model()

def get_download_link(text, filename="output.txt"):
    b64 = base64.b64encode(text.encode()).decode()
    href = f'<a href="data:file/txt;base64,{b64}" download="{filename}">📥 Download Output</a>'
    return href

with st.form("prompt_form"):
    prompt = st.text_area("Enter your prompt here:", height=150)
    col1, col2 = st.columns(2)
    with col1:
        max_len = st.slider("Maximum length", 50, 300, 100, help="Max number of tokens to generate.")
        temperature = st.slider("Creativity (temperature)", 0.1, 1.0, 0.7, help="Higher = more random output.")
    with col2:
        top_k = st.slider("Top-k sampling", 10, 100, 50, help="Controls diversity in output.")
    submit = st.form_submit_button("Generate")

if submit:
    if not prompt.strip():
        st.error("⚠️ Please enter a prompt before generating.")
    else:
        with st.spinner("Generating content..."):
            results = generator(
                prompt,
                max_length=max_len,
                do_sample=True,
                temperature=temperature,
                top_k=top_k,
                num_return_sequences=1
            )
        st.success("✅ Generation complete!")
        output = results[0]['generated_text']
        st.subheader("Generated Text:")
        st.write(output)

        if st.button("Copy to Clipboard"):
            st.clipboard_set(output)

        st.markdown(get_download_link(output), unsafe_allow_html=True)
st.caption("Adjust the sliders to experiment with the output’s style and randomness.")
import base64

def get_download_link(text, filename="output.txt"):
    b64 = base64.b64encode(text.encode()).decode()
    href = f'<a href="data:file/txt;base64,{b64}" download="{filename}">📥 Download Output</a>'
    return href

st.markdown(get_download_link(output), unsafe_allow_html=True)
