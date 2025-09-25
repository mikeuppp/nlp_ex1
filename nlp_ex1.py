import spacy

# Load the English language model
# You might need to download this model first if you haven't:
# python -m spacy download en_core_web_sm
nlp = spacy.load("en_core_web_sm")

# Define the text to be analyzed
text = "Natural Language Processing is a fascinating field."

# Process the text with the loaded NLP model
doc = nlp(text)

# Iterate through the tokens (words) and print their POS tags
for token in doc:
    print(f"Token: {token.text:<15} POS Tag: {token.pos_:<10} Fine-grained Tag: {token.tag_}")