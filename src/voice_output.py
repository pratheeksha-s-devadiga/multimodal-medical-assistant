import os
import tempfile
from playsound import playsound
from gtts import gTTS
from elevenlabs.client import ElevenLabs
import elevenlabs


# Load ElevenLabs API key securely from environment variable
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY")

if not ELEVENLABS_API_KEY:
    raise ValueError("ELEVENLABS_API_KEY not found. Please set it as an environment variable.")

# gTTS Function
def text_to_speech_with_gtts(text):
    """
    Convert text response into spoken voice using Google Text-to-Speech (gTTS).
    """
    tts = gTTS(text, lang="en", slow=False)
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    tts.save(temp_file.name)
    return temp_file.name

# ElevenLabs Function
def text_to_speech_with_elevenlabs(input_text):
    """
    Generate speech using ElevenLabs and return temporary file path.
    """
    client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

    audio = client.generate(
        text=input_text,
        voice="Aria",
        output_format="mp3_22050_32",
        model="eleven_turbo_v2"
    )

    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".mp3")
    elevenlabs.save(audio, temp_file.name)
    temp_file.close()

    return temp_file.name