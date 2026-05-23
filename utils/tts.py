import os
from dotenv import load_dotenv

from sarvamai import SarvamAI
from sarvamai.play import save

load_dotenv()

API_KEY = os.getenv("SARVAM_API_KEY")

client = SarvamAI(
    api_subscription_key=API_KEY
)

def generate_speech(text):

    audio = client.text_to_speech.convert(
        target_language_code="hi-IN",
        text=text,
        model="bulbul:v3",
        speaker="priya"
    )

    save(audio, "assets/output_audio.wav")

    return "assets/output_audio.wav"