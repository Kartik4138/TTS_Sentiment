# Empathy Engine
Emotion-Aware Speech Synthesis using Transformers and ElevenLabs

---

## Project Overview

Empathy Engine is an AI-powered speech synthesis system that dynamically modulates vocal characteristics based on the emotional content of input text.

Unlike traditional Text-to-Speech systems that generate monotonic output, this system:

- Detects emotion at the sentence level
- Computes emotional intensity
- Dynamically adjusts voice parameters
- Generates expressive, human-like speech
- Blends multiple emotional tones within a paragraph

The result is speech that sounds emotionally intelligent rather than robotic.

---

## How It Works

The system follows this pipeline:

Input Text
    ↓
Emotion Detection (Transformer Model)
    ↓
Intensity Scaling (Confidence + Linguistic Signals)
    ↓
Emotion to Voice Parameter Mapping
    ↓
ElevenLabs TTS Generation
    ↓
Final Expressive MP3 Output

---

## Core Features

### 1. Sentence-Level Emotion Detection

Each sentence is analyzed independently using a HuggingFace transformer model optimized for short text. This allows emotional transitions within a single paragraph.

### 2. Emotional Intensity Scaling

Intensity is calculated using:

- Model confidence score
- Linguistic amplifiers such as "very" or "extremely"
- Punctuation emphasis such as "!!!"

This ensures that subtle emotions remain subtle while intense expressions are amplified naturally.

### 3. Dynamic Voice Parameter Modulation

Voice characteristics are adjusted dynamically using:

- Stability
- Style
- Pitch
- Pace
- Pause duration
- Volume

Each emotion is mapped to a custom acoustic profile.


## Tech Stack

- Python
- FastAPI (async web framework)
- HuggingFace Transformers
- ElevenLabs API
- NLTK for sentence tokenization
- python-dotenv for environment configuration

---

# Setup Instructions

## 1. Clone the Repository

git clone https://github.com/your-username/empathy-engine.git
cd empathy-engine

## 2. Create a Virtual Environment

python -m venv venv

Activate it:

Mac or Linux:
source venv/bin/activate

Windows:
venv\Scripts\activate

## 3. Install Dependencies

pip install -r requirements.txt

## 4. Configure Environment Variables

Create a file named .env in the project root:

ELEVEN_API_KEY=your_api_key_here

Do not commit this file. It is excluded in .gitignore.

## 5. Run the Application

uvicorn main:app --reload

Open your browser and visit:

http://127.0.0.1:8000

Enter text and generate emotionally expressive audio.

---

# Design Decisions

## Why Use Intensity Scaling?

Emotion is not binary.

Instead of fixed mappings, we use a curve:

curve = intensity ** 0.6

This ensures:

- Subtle emotions remain subtle
- Intense emotions scale naturally
- Output avoids overacting

## Emotion to Voice Parameter Logic

Each emotion affects acoustic behavior differently:

Joy:
- Higher pitch
- Faster pace
- Increased style

Sadness:
- Lower pitch
- Slower pace
- Longer pauses
- High stability

Anger:
- Faster pace
- Lower stability
- Sharper pitch variation

Fear:
- Slight pitch increase
- Unstable pacing

Surprise:
- Sudden pitch spike
- Increased expressiveness

Disgust:
- Slight pitch drop
- Controlled delivery

Neutral:
- Balanced parameters

Example sadness mapping:

elif emotion == "sadness":
    return {
        "stability": 0.995,
        "style": 0.02,
        "pitch": 1.0 - (0.45 * curve),
        "pace": 1.0 - (0.5 * curve),
        "pause": int(900 + 1200 * curve),
        "volume": "very_soft"
    }

The goal is realism rather than theatrical exaggeration.

---

# Example Test Inputs

Joy:
This is the best day of my life!

Sadness:
I don't know how I am going to get through this.

Anger:
This is completely unacceptable.

Mixed Emotion:
I am proud of what we built. But I cannot ignore how exhausted I feel.

---

# Future Improvements

- Gemini-powered dynamic emotional modulation
- Emotion confidence visualization
- Real-time streaming audio
- Multi-voice personality switching
- Docker deployment

---

# Why This Project Matters

Human communication is emotional. Most AI voice systems ignore this dimension.

Empathy Engine translates emotional meaning into acoustic expression, moving toward emotionally intelligent AI systems.
