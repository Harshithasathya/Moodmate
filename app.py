import streamlit as st
from textblob import TextBlob
import random
import base64

# ------------------ Set Page Config ------------------
st.set_page_config(page_title="MoodMate", layout="centered")

# ------------------ Set Background Image ------------------
def set_background(image_file):
    with open(image_file, "rb") as img:
        encoded_string = base64.b64encode(img.read()).decode()
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpeg;base64,{encoded_string}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

set_background("background.jpg")  # Make sure this file exists in your folder

# ------------------ App Title ------------------
st.markdown("<h1 style='text-align: center; color: white;'>🌈 MoodMate: Detect Your Mood</h1>", unsafe_allow_html=True)
st.markdown("---")

# ------------------ Get Mood Function ------------------
def get_mood(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0.3:
        return "😊 Positive"
    elif polarity < -0.3:
        return "😞 Negative"
    else:
        return "😐 Neutral"

# ------------------ Mood History ------------------
if 'mood_history' not in st.session_state:
    st.session_state.mood_history = []

# ------------------ User Input ------------------
user_input = st.text_area("📝 How are you feeling today?", height=150)

# ------------------ Analyze Button ------------------
if st.button("🔍 Analyze Mood"):
    if user_input.strip():
        mood = get_mood(user_input)
        st.session_state.mood_history.append((user_input, mood))
        st.success(f"**Detected Mood:** {mood}")
    else:
        st.warning("Please enter something to analyze.")

# ------------------ Mood History Display ------------------
if st.session_state.mood_history:
    st.subheader("📈 Your Mood History (this session)")
    for idx, (text, mood) in enumerate(reversed(st.session_state.mood_history), 1):
        st.markdown(f"**{idx}.** _\"{text}\"_ → **{mood}**")

# ------------------ Motivational Quotes ------------------
quotes = [
    "🌟 You're stronger than you think.",
    "🌈 Every day is a fresh start.",
    "💙 You matter. Always.",
    "🍃 Breathe. You’ve got this.",
    "🚀 Keep going. Better days are ahead.",
    "🔥 Your story isn’t over yet.",
    "🌻 One small step at a time.",
    "✨ Believe in your inner light.",
    "🌌 Even the darkest night ends with sunrise."
]

if st.button("💡 Need Motivation?"):
    st.info(random.choice(quotes))

# ------------------ Footer ------------------
st.markdown("---")
st.markdown("<p style='text-align: center; color: white;'>Made with ❤️ using Streamlit & TextBlob</p>", unsafe_allow_html=True)
