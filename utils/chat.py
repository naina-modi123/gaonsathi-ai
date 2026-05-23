import os
from dotenv import load_dotenv
from sarvamai import SarvamAI

from utils.prompts import SYSTEM_PROMPT

load_dotenv()

API_KEY = os.getenv("SARVAM_API_KEY")

client = SarvamAI(
    api_subscription_key=API_KEY
)

def generate_response(user_query):

    response = client.chat.completions(
        model="sarvam-105b",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_query
            }
        ]
    )

    return response.choices[0].message.content