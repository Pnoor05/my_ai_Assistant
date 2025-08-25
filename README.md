My AI Assistant
A modular, voice-controlled desktop AI assistant built in Python. This project demonstrates modern software development practices including Object-Oriented Programming (OOP), API integration, and modular design to create a robust and extensible personal assistant.

https://img.shields.io/badge/Python-3.8%252B-blue?logo=python
https://img.shields.io/badge/Status-Functional%2520Prototype-success
https://img.shields.io/badge/License-MIT-green

🚀 Features
Voice Interaction: Seamless speech-to-text and text-to-speech capabilities for natural communication.

Intelligent Query Processing: Leverages the OpenAI GPT API to answer complex questions and engage in conversation.

Web Integration: Perform web searches, get Wikipedia summaries, and fetch the latest news headlines.

System Automation: Open websites and applications with simple voice commands.

Personalized Experience: Local SQLite database remembers user details for a personalized experience.

Modular Architecture: Clean, maintainable codebase with separated concerns for easy development and scaling.

🛠️ Tech Stack & Architecture
This project is built with a focus on a modular, object-oriented architecture:

Core Language: Python 3

Voice Processing: speech_recognition (for STT), pyttsx3 (for TTS)

APIs & Web Services:

openai (GPT-based intelligence)

googlesearch-python (Web search)

wikipedia (Knowledge summaries)

requests (News API integration)

Data Persistence: sqlite3 for local data storage

Software Principles: Object-Oriented Programming (OOP), Separation of Concerns, Modular Design

Project Structure
text
my_ai_assistant/
├── main.py              # Main application entry point
├── assistant.py         # Core assistant logic & orchestrator
├── voice_module.py      # Voice input/output class (Speech-to-Text, Text-to-Speech)
├── web_search.py        # Web API integration class (Search, News, Wikipedia)
├── database.py          # SQLite database handler class
├── utils.py             # Helper functions (time, date formatting)
├── config.json          # Configuration settings (API keys, settings)
├── requirements.txt     # Project dependencies
└── README.md
