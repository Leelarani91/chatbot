
import streamlit as st
import os
import time
from dotenv import load_dotenv
from groq import Groq

# ---------------------------------------
# 1. Load API Key
# ---------------------------------------

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# ---------------------------------------
# 2. Page Configuration
# ---------------------------------------

st.set_page_config(
    page_title="AI Buddy",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------
# 3. Custom CSS Design
# ---------------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #10172a, #172554, #312e81);
    color: white;
}

/* Main heading */
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    color: #ffffff;
    padding: 10px;
}

.subtitle {
    text-align: center;
    color: #c7d2fe;
    font-size: 16px;
    margin-bottom: 25px;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: rgba(255,255,255,0.09);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 18px;
    padding: 15px;
    margin-bottom: 12px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827, #312e81);
}

/* Buttons */
.stButton > button {
    width: 100%;
    border-radius: 12px;
    border: 1px solid #818cf8;
    background-color: #3730a3;
    color: white;
    font-weight: 600;
    padding: 10px;
    transition: 0.3s;
}

.stButton > button:hover {
    background-color: #6366f1;
    color: white;
    border-color: #a5b4fc;
}

/* Chat input */
[data-testid="stChatInput"] {
    border-radius: 15px;
}

/* Welcome cards */
.welcome-card {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 18px;
    padding: 20px;
    text-align: center;
    margin-bottom: 12px;
    min-height: 115px;
}

.welcome-card h3 {
    color: #c4b5fd;
    font-size: 19px;
}

.welcome-card p {
    color: #e0e7ff;
    font-size: 14px;
}

/* Footer */
.footer {
    text-align: center;
    color: #c7d2fe;
    font-size: 13px;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------------------
# 4. Connect to Groq
# ---------------------------------------

if not api_key:
    st.error("Groq API key not found. Please check your .env file.")
    st.stop()

client = Groq(api_key=api_key)

# ---------------------------------------
# 5. Session State
# ---------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

# ---------------------------------------
# 6. Sidebar
# ---------------------------------------

with st.sidebar:

    st.markdown("# 🤖 AI BUDDY")

    st.markdown("### Your Friendly AI Assistant")

    st.divider()

    st.markdown("### ✨ Features")

    st.markdown("""
    - 💬 Smart Conversations
    - 🧠 AI Powered Answers
    - ⚡ Fast Responses
    - 📚 Learning Assistant
    - 💡 Creative Ideas
    """)

    st.divider()

    st.markdown("### 📊 Chat Statistics")

    st.metric(
        "Total Messages",
        len(st.session_state.messages)
    )

    st.metric(
        "Conversations",
        len(st.session_state.messages) // 2
    )

    st.divider()

    if st.button("🗑️ Clear Conversation"):

        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.divider()

    st.markdown("### ⚙️ Technology")

    st.markdown("""
    🐍 Python

    🌐 Streamlit

    ⚡ Groq API

    🧠 GPT-OSS 120B
    """)

    st.caption("Made with ❤️ using Python")

# ---------------------------------------
# 7. Main Heading
# ---------------------------------------

st.markdown(
    '<div class="main-title">✨ Welcome to AI Buddy 🤖</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your intelligent companion for learning, coding and creativity!'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# ---------------------------------------
# 8. Welcome Screen
# ---------------------------------------

if not st.session_state.messages:

    st.markdown(
        "<h2 style='text-align:center;color:#ffffff;'>"
        "What would you like to explore today? 🚀"
        "</h2>",
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="welcome-card">
        <h3>💻 Coding</h3>
        <p>Learn Python, Java and programming.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("🐍 Explain Python", key="python"):
            st.session_state.pending_prompt = "Explain Python in simple English with an example."
            st.rerun()

    with col2:
        st.markdown("""
        <div class="welcome-card">
        <h3>🧠 Learning</h3>
        <p>Understand AI, ML and technology.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("🤖 What is AI?", key="ai"):
            st.session_state.pending_prompt = "What is Artificial Intelligence? Explain simply."
            st.rerun()

    with col3:
        st.markdown("""
        <div class="welcome-card">
        <h3>💡 Creativity</h3>
        <p>Explore ideas and creative projects.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("💡 Give me an idea", key="idea"):
            st.session_state.pending_prompt = "Give me an interesting creative project idea using Python."
            st.rerun()

# ---------------------------------------
# 9. Display Chat History
# ---------------------------------------

for message in st.session_state.messages:

    avatar = "🧑‍💻" if message["role"] == "user" else "🤖"

    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# ---------------------------------------
# 10. User Input
# ---------------------------------------

user_input = st.chat_input(
    "💬 Type your message here..."
)

prompt = user_input or st.session_state.pending_prompt

if prompt:

    st.session_state.pending_prompt = None

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant", avatar="🤖"):

        try:

            with st.spinner("🤖 AI Buddy is thinking..."):

                stream = client.chat.completions.create(

                    model="openai/gpt-oss-120b",

                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are AI Buddy, a friendly and helpful AI assistant. "
                                "Give clear, accurate and simple answers. "
                                "Use examples wherever helpful. "
                                "Be friendly and encouraging."
                            )
                        }
                    ] + st.session_state.messages,

                    temperature=0.7,
                    max_completion_tokens=1024,
                    stream=True
                )

                def response_generator():

                    for chunk in stream:

                        content = chunk.choices[0].delta.content

                        if content:
                            yield content

                answer = st.write_stream(response_generator())

            # Save AI response
            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:

            st.error("Sorry! Something went wrong.")

            st.exception(e)

            st.session_state.messages.pop()

# ---------------------------------------
# 11. Footer
# ---------------------------------------

st.markdown("""
<div class="footer">
    ✨ AI Buddy | Powered by Python, Streamlit and Groq
    <br>
    Your ideas, our intelligence! 🚀
</div>
""", unsafe_allow_html=True)
