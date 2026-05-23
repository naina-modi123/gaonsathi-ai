import streamlit as st
from streamlit_mic_recorder import mic_recorder

from utils.stt import transcribe_audio
from utils.chat import generate_response
from utils.tts import generate_speech

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="GaonSathi AI",
    page_icon="🎤",
    layout="centered"
)
st.markdown(
    """
    <style>

    div.stButton > button:first-child {
        background-color: #2E8B57;
        color: white;
        border-radius: 14px;
        border: none;
        padding: 14px 24px;
        font-size: 20px;
        font-weight: 600;
        transition: all 0.3s ease;
        box-shadow: 0px 4px 12px rgba(46,139,87,0.25);
    }

    div.stButton > button:first-child:hover {
        background-color: #256F46;
        transform: scale(1.02);
    }

    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- HEADER ---------------- #

st.markdown(
    """
    <div style='text-align: center; padding-top: 30px;'>

    <h1 style='font-size: 4rem; color: #1E5631; margin-bottom: 10px;'>
    🎤 GaonSathi AI
    </h1>

    <p style='font-size: 1.5rem; color: #2F2F2F; font-weight: 500;'>
    Voice-first productivity for Bharat users
    </p>

    <p style='font-size: 1rem; color: #5F5F5F;'>
    Speak naturally in Hindi or Hinglish using your microphone.
    </p>

    </div>
    """,
    unsafe_allow_html=True
)

st.write("")
if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- MIC CARD ---------------- #

st.markdown(
    """
    <div style="
        background-color: #FFFDF8;
        padding: 25px;
        border-radius: 18px;
        border: 1px solid #ECE7DC;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.04);
        margin-top: 30px;
        margin-bottom: 10px;
    ">

    <h4 style='color:#2B2B2B; margin-bottom:15px;'>
    🎙️ Speak Your Query
    </h4>

    <p style='color:#666666; margin-top:-8px;'>
    Ask questions naturally in Hindi or Hinglish.
    </p>

    </div>
    """,
    unsafe_allow_html=True
)

# ---------------- MIC RECORDER ---------------- #

audio = mic_recorder(
    start_prompt="🎙️ Tap to Speak",
    stop_prompt="⏹️ Stop Recording",
    just_once=True,
    use_container_width=True
)

# ---------------- IDLE STATE ---------------- #

if audio is None:

    st.markdown(
        """
        <div style="
            margin-top:20px;
            text-align:center;
            padding:16px;
            background-color:#F4F8F4;
            border-radius:14px;
            color:#2E8B57;
            font-size:18px;
            font-weight:500;
            border:1px solid #D8E8D8;
        ">
        🌿 Ready to listen...
        </div>
        """,
        unsafe_allow_html=True
    )

# ---------------- PROCESS AUDIO ---------------- #

if audio:

    st.markdown(
        """
        <div style="
            margin-top:20px;
            text-align:center;
            padding:16px;
            background-color:#E8F5E9;
            border-radius:14px;
            color:#1E5631;
            font-size:18px;
            font-weight:600;
            border:1px solid #B7DDBD;
            box-shadow:0px 4px 12px rgba(46,139,87,0.12);
        ">
        🎙️ Listening complete. Processing your request...
        </div>
        """,
        unsafe_allow_html=True
    )

    audio_bytes = audio["bytes"]

    # Save audio
    with open("assets/input_audio.wav", "wb") as f:
        f.write(audio_bytes)

    # Speech-to-text
    transcription = transcribe_audio("assets/input_audio.wav")

    # AI response
    ai_response = generate_response(str(transcription))
    st.session_state.history.append({
        "query": transcription,
        "response": ai_response
    })

    # Text-to-speech
    audio_path = generate_speech(ai_response)

    # ---------------- SUCCESS CARD ---------------- #

    st.markdown(
        """
        <div style="
            background-color: #E8F5E9;
            padding: 18px;
            border-radius: 12px;
            border-left: 6px solid #2E8B57;
            margin-top: 20px;
            color: #1E5631;
            font-weight: 600;
        ">
        ✅ Voice recorded successfully!
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------------- TRANSCRIPTION CARD ---------------- #

    st.markdown(
        f"""
        <div style="
            background-color: #FFFDF8;
            padding: 20px;
            border-radius: 14px;
            border: 1px solid #ECE7DC;
            margin-top: 20px;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.03);
        ">

        <h4 style='color:#2B2B2B; margin-bottom:12px;'>
        📝 Transcription
        </h4>

        <p style='font-size:18px; color:#444444; line-height:1.6;'>
        {transcription}
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------------- AI RESPONSE CARD ---------------- #

    st.markdown(
        """
        <div style="
            background-color: #F7FAF7;
            padding: 20px;
            border-radius: 14px;
            border: 1px solid #DDE8DD;
            margin-top: 20px;
            box-shadow: 0px 4px 10px rgba(0,0,0,0.03);
        ">
        """,
        unsafe_allow_html=True
    )

    st.markdown("### 🤖 GaonSathi Response")

    st.write(ai_response)

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )

    # ---------------- AUDIO PLAYER ---------------- #

    audio_file = open(audio_path, "rb")
    audio_bytes = audio_file.read()

    st.audio(audio_bytes, format="audio/wav")

    st.markdown(
        "</div>",
        unsafe_allow_html=True
    )
    # ---------------- CONVERSATION HISTORY ---------------- #

if st.session_state.history:

    st.write("")
    st.write("")

    st.markdown(
        """
        <h3 style='color:#1E5631; margin-top:30px;'>
        🌿 Recent Conversations
        </h3>
        """,
        unsafe_allow_html=True
    )

    for chat in reversed(st.session_state.history):

        st.markdown(
            f"""
            <div style="
                background-color:#FFFDF8;
                padding:18px;
                border-radius:16px;
                margin-top:18px;
                border:1px solid #ECE7DC;
                box-shadow:0px 3px 10px rgba(0,0,0,0.03);
            ">

            <p style='color:#2E8B57; font-weight:600; margin-bottom:8px;'>
            🎤 You
            </p>

            <p style='font-size:17px; color:#333333;'>
            {chat["query"]}
            </p>

            <hr style='margin-top:12px; margin-bottom:12px; border:0.5px solid #E5E7EB;'>

            <p style='color:#1E5631; font-weight:600; margin-bottom:8px;'>
            🤖 GaonSathi
            </p>

            <p style='font-size:17px; color:#444444; line-height:1.6;'>
            {chat["response"]}
            </p>

            </div>
            """,
            unsafe_allow_html=True
        )