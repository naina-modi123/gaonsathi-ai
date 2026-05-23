import os
from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv()

API_KEY = os.getenv("SARVAM_API_KEY")

client = SarvamAI(
    api_subscription_key=API_KEY
)

def transcribe_audio(audio_path):

    response = client.speech_to_text.transcribe(
        file=open(audio_path, "rb"),
        model="saaras:v3",
        mode="transcribe",
        language_code="hi-IN"
    )

    return response.transcript