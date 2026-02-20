import logging
import speech_recognition as sr
from pydub import AudioSegment
from io import BytesIO

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

audio_filepath = "user_voice_test.wav"

def record_audio(file_path=audio_filepath, boost_db=13, timeout=10):
    """Record audio from microphone with optional volume boost."""
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            logging.info("Adjusting for ambient noise....")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            
            logging.info("Start speaking now... (Recording will stop when you pause)")
            audio_data = recognizer.listen(source, timeout=timeout, phrase_time_limit=None)
            logging.info("Recording Complete!...")

            # Convert to WAV
            wav_data = audio_data.get_wav_data()
            audio_segment = AudioSegment.from_wav(BytesIO(wav_data))
            
            # Boost volume
            if boost_db > 0:
                audio_segment = audio_segment + boost_db
            
            audio_segment.export(file_path, format="wav")
            logging.info(f"Audio saved to {file_path}")

    except Exception as e:
        logging.error(f"An error occurred: {e}")


# Groq STT 
import os
from groq import Groq

def transcribe_with_groq(GROQ_API_KEY, audio_filepath, stt_model="whisper-large-v3"):
    """Transcribe audio using Groq API."""
    client = Groq(api_key=GROQ_API_KEY)
    with open(audio_filepath, "rb") as audio_file:
        transcription = client.audio.transcriptions.create(
            model=stt_model,
            file=audio_file,
            language="en"
        )
    return transcription.text
