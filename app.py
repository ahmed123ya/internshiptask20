from flask import Flask, request, render_template, jsonify
from pymongo import MongoClient
from datetime import datetime
import spacy
import random

app = Flask(__name__)

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

# MongoDB setup
client = MongoClient("mongodb://localhost:27017/")
db = client["chatbot"]
chat_collection = db["conversations"]

# In-memory context (simple version)
context = {"name": None}

# Joke data
jokes = [
    "Why did the scarecrow win an award? Because he was outstanding in his field!",
    "What’s orange and sounds like a parrot? A carrot.",
    "Why don’t skeletons fight each other? They don’t have the guts."
    "Why don’t scientists trust atoms? Because they make up everything!",
    "I told my computer I needed a break, and it said 'No problem, I’ll go to sleep.'",
    "Why did the chatbot get promoted? Because it had great ‘convo’-cation skills!",
    "Parallel lines have so much in common… it’s a shame they’ll never meet.",
    "What’s a computer’s favorite beat? An algo-rhythm!",
    "Why did the Python live on land? Because it was above C-level!"
]

# Intent detection
def detect_intent(text):
    text = text.lower()
    if "hello" in text or "hi" in text:
        return "greeting"
    elif "time" in text:
        return "time"
    elif "weather" in text:
        return "weather"
    elif "joke" in text:
        return "joke"
    elif "bye" in text or "exit" in text:
        return "exit"
    else:
        return "unknown"

# Extract name using spaCy NER
def get_name(text):
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    return None

# Generate response
def generate_response(user_input):
    global context
    intent = detect_intent(user_input)

    if context["name"] is None:
        name = get_name(user_input)
        if name:
            context["name"] = name
            return f"Nice to meet you, {name}!"

    if intent == "greeting":
        return f"Hello {context.get('name', '')}! How can I help you today?"
    elif intent == "time":
        now = datetime.now().strftime("%H:%M:%S")
        return f"The current time is {now}."
    elif intent == "weather":
        return "The weather is sunny with a chance of clouds ☀️ (mocked)."
    elif intent == "joke":
        return random.choice(jokes)
    elif intent == "exit":
        return "Goodbye! Have a nice day!"
    else:
        return "Sorry, I didn't understand that."

# Home route
@app.route("/")
def index():
    return render_template("index.html")

# Chat endpoint
@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    bot_response = generate_response(user_message)

    # Save to MongoDB
    chat_collection.insert_one({
        "timestamp": datetime.utcnow(),
        "user": user_message,
        "bot": bot_response
    })

   
    return jsonify({"response": bot_response})

if __name__ == "__main__":
    app.run(debug=True)
