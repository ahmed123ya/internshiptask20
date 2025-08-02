# 🤖 Context-Aware Chatbot using Python, NLP, MongoDB & Voice

## 📌 Project Overview

This is a simple context-aware chatbot built using **Python**, **Flask**, **NLP (spaCy)**, and an **HTML/CSS frontend**. It supports:

- Multi-turn conversations with context (name, preferences, etc.)
- Intent detection
- Named Entity Recognition
- Voice input & output (in-browser using Web Speech API)
- MongoDB integration to store conversations

---

## 🚀 Features

✅ Context-aware replies (remembers your name, preferences)  
✅ Voice input and output using **Web Speech API**  
✅ 5+ intents: greetings, time, weather (mocked), jokes, exit  
✅ MongoDB storage for chat history  
✅ Simple and beautiful web UI  

---

## 🛠 Tech Stack

- Backend: Python, Flask, spaCy
- Frontend: HTML, CSS, JavaScript
- Voice: Web Speech API (SpeechRecognition + SpeechSynthesis)
- Database: MongoDB

---

## 🧠 How It Works

1. User types or speaks a message via browser.
2. Message is sent to Flask backend.
3. Bot processes it using spaCy for NLP:
   - Intent detection
   - NER (e.g., recognizing names)
4. Bot responds with relevant output.
5. Browser speaks the response aloud.
6. Conversation is stored in MongoDB for future context.

---
internshiptask20
├── app.py
├── templates/
│   └── index.html
├── requirements.txt
└── README.md

## 💻 Installation & Run
python -r install requirements.txt

### 1. Clone the repository

git clone https://github.com/ahmed123ya/internshiptask20.git

## Run the App
python app.py