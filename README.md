# Empathy Engine 🎙️

Empathy Engine is an AI-powered application that converts text into emotionally expressive speech.  
It detects the emotion present in the input text and generates corresponding voice output with an interactive waveform-based audio player.

This project combines natural language processing and text-to-speech synthesis to create a more human-like and engaging AI voice experience.

---

## ✨ Features

- Emotion detection from text using a transformer-based NLP model
- Emotion-aware voice generation
- Expressive speech synthesis using ElevenLabs API
- Interactive waveform-based audio playback using WaveSurfer.js
- Play/Pause control for generated voice
- Download generated audio
- Emotion and confidence score display
- FastAPI backend with simple web interface
- Generated audio files saved using emotion-based filenames

---

## 🧠 System Workflow

User Text Input  
↓  
Emotion Detection (Transformer Model)  
↓  
Emotion Classification + Confidence Score  
↓  
Emotion-to-Voice Mapping  
↓  
Speech Generation (ElevenLabs API)  
↓  
Waveform Playback + Download Option  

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
- WaveSurfer.js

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
│   └── (generated audio files)
│
├── .env
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/empathy-engine.git
cd empathy-engine
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

**Windows**
```bash
venv\Scripts\activate
```

**Mac/Linux**
```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
ELEVENLABS_API_KEY=your_api_key_here
```

You can get your API key from the ElevenLabs dashboard.

---

## ▶️ Running the Application

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Open the application in your browser:

```
http://127.0.0.1:8000
```

---

## 📸 Demo Inputs

### Joy
```text
I am extremely happy and excited about this opportunity. This is the best news I've received all week!
```

### Sadness
```text
I had a really tough day. I feel overwhelmed, exhausted, and a little hopeless right now.
```

### Anger
```text
This situation is incredibly frustrating and unacceptable. I am really upset about how things were handled.
```

### Fear
```text
I'm really worried about what might happen next. The uncertainty is making me feel anxious and nervous.
```

---

## 🎧 Output

The application displays:

* Detected emotion
* Confidence score
* Interactive waveform for generated audio
* Play/Pause functionality
* Download option for generated voice output

Generated audio files are stored in the `output/` folder with emotion-based filenames.

Example:
```bash
joy_a1b2c3.mp3
sadness_d4e5f6.mp3
anger_g7h8i9.mp3
```

---

## 🚀 Future Improvements

* Support multiple speakers and voice profiles
* Add more advanced emotion intensity control
* Store generation history in the UI
* Deploy the application for public access
* Improve responsiveness for mobile devices

---

## 📌 Author

Developed as part of an AI internship assessment project demonstrating the integration of NLP-based emotion detection with expressive speech synthesis and interactive audio visualization.
