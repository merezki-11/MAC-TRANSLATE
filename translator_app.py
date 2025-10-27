import warnings
warnings.filterwarnings('ignore')
# Importing the MarianMTModel and the MarianTokenizer classes from the transformers library
# They come from the Huggingface Library
from transformers import MarianMTModel, MarianTokenizer

# Load the Pretrained model and the Marian MODEL and  tokenizer
# "Helsinki-NLP/opus-mt-en-es" is the pre-trained model, MarianMTModel is the machine that uses the pretrained model to do the actual translation work and MarianTokenizer breaks down the sentence into tokens for easy understanding.
# the from_pretrained method is used to load pretrained models
model_name = "Helsinki-NLP/opus-mt-en-es"
model = MarianMTModel.from_pretrained(model_name)
tokenizer = MarianTokenizer.from_pretrained(model_name)

# Define a function for translation that takes in the text (english) and return the translation
def translate_to_spanish(text):
     # Tokenize input text
    inputs = tokenizer(text, return_tensors="pt", padding=True)

    # Generate the translation
    translated_tokens = model.generate(**inputs)

    # Decode the output tokens to get the Spanish Sentence
    translated_text = tokenizer.decode(translated_tokens[0], skip_special_tokens=True)
    return translated_text


# Call the function
if __name__ == "__main__":
    print("English to Spanish Translator (type 'exit' to quit)\n")
    while True:
        english_text = input("Enter English text: ").strip()
        if english_text.lower() == "exit":
            print("👋 Goodbye!")
            break
        spanish_translation = translate_to_spanish(english_text)
        print(f"→ Spanish: {spanish_translation}\n")