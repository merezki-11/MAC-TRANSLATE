# import necessary libraries
import warnings
warnings.filterwarnings('ignore')
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from transformers import MarianMTModel, MarianTokenizer

# Load the model and tokenizer
model_name = "Helsinki-NLP/opus-mt-en-es"
model = MarianMTModel.from_pretrained(model_name)
tokenizer = MarianTokenizer.from_pretrained(model_name)

# Initializing the FastAPI app
app = FastAPI(title="MAC-Translate", description="English → Spanish Translation API", version="1.0")

# Define the input Structure
class TranslationRequest(BaseModel):
    text: str

# Define a helper function
def translate_to_spanish(text: str):
    inputs = tokenizer(text, return_tensors="pt", padding=True)
    translated_tokens = model.generate(**inputs)
    translated_text = tokenizer.decode(translated_tokens[0], skip_special_tokens=True)
    return translated_text

# API endpoint
@app.post("/translate")
def translate(request: TranslationRequest):
    # Check for empty or blank inputs
    if not request.text.strip():
        raise HTTPException
    translation = translate_to_spanish(request.text)
    return{"original_text": request.text, "translated_text": translation}

