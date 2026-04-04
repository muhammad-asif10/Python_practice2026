from transformers import pipeline

# Load sentiment-analysis pipeline (uses pretrained BERT)
classifier = pipeline("sentiment-analysis")

# Test sentences
sentences = [
    "I love this product!",
    "This is the worst experience ever",
    "Amazing, I totally recommend it",
    "I hate this, very disappointing"
]

# Predict
results = classifier(sentences)
for sent, res in zip(sentences, results):
    print(f"Text: {sent}")
    print(f"Label: {res['label']}, Score: {res['score']:.4f}\n")