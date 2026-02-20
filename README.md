# Multimodal Medical Assistant (Voice, Image & Text)

A multimodal AI system that assists in preliminary medical analysis using voice input and medical image understanding. The system integrates speech recognition, computer vision, and large language models to simulate an AI-powered doctor-patient interaction.

## Project Overview

- This project enables users to describe symptoms through voice input and upload a medical image for analysis.
- The system processes both speech and visual data to generate a concise medical response.
- The final response is provided in both text and synthesized voice format using text-to-speech.

## Problem Statement

- Access to preliminary medical guidance can be limited by time and availability.
- This project demonstrates how multimodal AI systems can assist in early-stage symptom analysis by combining speech and image understanding.

Note: This project is developed to demonstrate the integration of multimodal AI technologies and is not intended for real medical diagnosis.

## System Workflow

- The user provides voice input describing symptoms.
- The audio is transcribed using Groq’s Whisper-based speech-to-text model.
- The user uploads a medical image for analysis.
- The AI model processes both the transcribed text and the image.
- A medical response is generated using a vision-language model.
- The response is converted into speech using Google Text-to-Speech (gTTS).

## Features

- Voice-based symptom input
- Medical image analysis
- Multimodal reasoning using vision and language models
- Text and voice-based AI responses
- User-friendly interface built with Gradio

## Deployment

The application is deployed using Gradio.

Live Application:
https://huggingface.co/spaces/pratheekshasdevadiga19/ai_doctor_with_vision_and_voice

## Tech Stack

Programming Language:

- Python

Frontend Interface:

- Gradio

Speech Recognition:

- Groq Whisper Model

Text-to-Speech:

- Google Text-to-Speech (gTTS)

Image Analysis:

- Meta LLaMA Vision Model (via Groq API)

Supporting Libraries:

- NumPy
- Pillow
- Requests
- pydub
- SpeechRecognition
- playsound
