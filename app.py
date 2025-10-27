import streamlit as st
import requests
import warnings
warnings.filterwarnings("ignore")

# Basic Structure
# Streamlit app title and description
st.set_page_config(page_title="MAC-Translate", page_icon="🌍")
st.title("MAC-Translate")
st.write("Welcome to the MAC-Translate App!")
st.write("This app Translates English text to Spanish using an AI model powered by Hugging Face and FastAPI.")

# Input text box
english_text = st.text_area("Enter Your English Text Below 👇",height=150, placeholder="Type something in English...")

# Translate Button
if st.button("Translate"):
    if not english_text.strip():
        st.warning("⚠️ Please enter some text before translating.")

    else:
        #Send request to FastAPI backend
        try:
            response = requests.post(
                "http://127.0.0.1:8000/translate",  # FastAPI URL
                json={"text": english_text}
            )
            if response.status_code == 200:
                result = response.json()
                st.success("✅ Translation successful!")
                st.write(f"**Spanish Translation**: {result["translated_text"]}")
            else:
                st.error(f"❌ Error: {response.text}")


        except Exception as e:
            st.error(f"🚫 Unable to connect to the translation API. Make sure FastAPI is running.\n\nError: {e}")