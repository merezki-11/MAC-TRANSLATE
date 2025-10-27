🌍 MAC-Translate

The MAC-Translate is an English-to-Spanish translation app built using **Hugging Face Transformers**, **FastAPI**, and **Streamlit**.

How It Works
- The **FastAPI backend** hosts the translation model (`Helsinki-NLP/opus-mt-en-es`).
- The **Streamlit frontend** sends English text to the backend and displays the Spanish translation.

Tech Stack
- FastAPI  
- Streamlit  
- Hugging Face Transformers  
- MarianMT Model

It consists of:

\- A Python File (`main.py`) which runs a FastAPI backend server. It’s what your frontend app (the Streamlit app) will connect to.

\- A Python script (`app.py`) that serves as our frontend (UI)which basically send text to your FastAPI API (main.py), get the translated Spanish text back, and display both in a simple web interface.


How to Run
1. Clone the repo:
   ```bash
   git clone https://github.com/merezki-11/MAC-Translate

2. Install dependencies:

pip install -r requirements.txt

3. Run FastAPI:

uvicorn main:app --reload

4. In a new terminal, run Streamlit:

streamlit run app.py

Example
Input: How are you?
Output: ¿Cómo estás?

Created by Macnelson Chibuike