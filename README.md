# Empathy Engine 🎙️

Empathy Engine is an AI-powered system that converts text into emotionally expressive speech.  
It analyzes the emotional tone of the input text and dynamically generates voice output that reflects the detected emotion.

This project demonstrates how natural language processing and text-to-speech synthesis can be combined to create more human-like AI voice interactions.

---

## ✨ Features

- Emotion detection from text using a transformer-based NLP model
- Emotion-to-voice mapping for expressive speech synthesis
- Dynamic voice generation using ElevenLabs TTS
- Real-time waveform visualization for generated audio
- Download generated audio output
- Interactive web interface for testing the system
- FastAPI backend for scalable API design

---

## 🧠 System Architecture

User Text Input  
↓  
Emotion Detection (Transformer Model)  
↓  
Emotion Classification + Confidence Score  
↓  
Emotion-to-Voice Mapping  
↓  
Expressive Speech Generation (ElevenLabs API)  
↓  
Waveform Visualization + Audio Playback  

---

## 🛠️ Tech Stack

### Backend
- Python
- FastAPI

### AI / NLP
- HuggingFace Transformers
- Emotion Classification Model

### Speech Generation
- ElevenLabs Text-to-Speech API

### Frontend
- HTML
- TailwindCSS
- JavaScript
- WaveSurfer.js (Audio Waveform Visualization)

---

## 📁 Project Structure

```bash
empathy-engine
│
├── app
│   ├── main.py
│   ├── emotion_model.py
│   ├── voice_mapper.py
│   └── tts_engine.py
│
├── templates
│   └── index.html
│
├── output
│   └── speech.mp3
│
├── requirements.txt
└── README.md


---

## ⚙️ Installation

Clone the repository:


[git clone https://github.com/YOUR_USERNAME/empathy-engine.git](https://github.com/Charukesh-pyla/empathy-engine.git)

cd empathy-engine


Create a virtual environment:


python -m venv venv


Activate the environment

Windows:


venv\Scripts\activate


Mac/Linux:


source venv/bin/activate


Install dependencies:


pip install -r requirements.txt


---

## 🔑 Environment Variables

Create a `.env` file in the project root:


ELEVENLABS_API_KEY=your_api_key_here


You can obtain an API key from the ElevenLabs dashboard.

---

## ▶️ Running the Application

Start the FastAPI server:


uvicorn app.main:app --reload


Open the application in your browser:


http://127.0.0.1:8000


---

## 📸 Demo

Example Input:


"I am extremely happy about this opportunity!"


Output:

- Emotion detected: **Joy**
- Confidence score: **0.99**
- Generated emotional speech with waveform visualization
- Downloadable audio output

---

## 🚀 Future Improvements

- Support multiple voice styles and speakers
- Improve emotion intensity scaling
- Add real-time voice modulation controls
- Deploy the application for public access
- Enhance UI animations and interaction

---

## 📌 Author

Developed as part of an AI engineering assessment project demonstrating the i
