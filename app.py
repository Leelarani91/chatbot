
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
# 3. Attractive UI Design
# ---------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

/* Main Application */
.stApp {
    background: linear-gradient(135deg, #f5f3ff, #eef2ff, #fdf2f8);
    color: #25234a;
    font-family: 'Poppins', sans-serif;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

/* Main Heading */
.main-title {
    text-align: center;
    font-size: 46px;
    font-weight: 800;
    letter-spacing: -1.5px;
    background: linear-gradient(90deg, #6366f1, #9333ea, #ec4899);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    padding: 15px 5px 5px 5px;
}

.subtitle {
    text-align: center;
    color: #77749b;
    font-size: 15px;
    margin-bottom: 30px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #312e81, #4338ca, #6d28d9);
    border-right: 1px solid rgba(255,255,255,0.2);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] [data-testid="stMetric"] {
    background: rgba(255,255,255,0.13);
    padding: 14px;
    border-radius: 14px;
    border: 1px solid rgba(255,255,255,0.18);
}

/* Sidebar Divider */
[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.25);
}

/* Chat Messages */
[data-testid="stChatMessage"] {
    background: rgba(255,255,255,0.9);
    border: 1px solid #e3e0f7;
    border-radius: 20px;
    padding: 18px;
    margin-bottom: 16px;
    box-shadow: 0 5px 18px rgba(79,70,229,0.07);
    transition: all 0.3s ease;
}

[data-testid="stChatMessage"]:hover {
    box-shadow: 0 8px 24px rgba(79,70,229,0.13);
    transform: translateY(-2px);
}

[data-testid="stChatMessage"] p {
    color: #29264d;
    line-height: 1.7;
}

/* Chat Input */
[data-testid="stChatInput"] {
    background: white;
    border: 2px solid #ddd6fe;
    border-radius: 18px;
    box-shadow: 0 6px 25px rgba(99,102,241,0.12);
}

[data-testid="stChatInput"]:focus-within {
    border-color: #8b5cf6;
    box-shadow: 0 0 0 3px rgba(139,92,246,0.13);
}

/* Buttons */
.stButton > button {
    width: 100%;
    min-height: 45px;
    border-radius: 14px;
    border: 1px solid #c4b5fd;
    background: linear-gradient(110deg, #6366f1, #9333ea);
    color: white;
    font-family: 'Poppins', sans-serif;
    font-size: 14px;
    font-weight: 600;
    padding: 10px 15px;
    box-shadow: 0 5px 12px rgba(99,102,241,0.18);
    transition: all 0.3s ease;
}

.stButton > button:hover {
    background: linear-gradient(110deg, #4f46e5, #7e22ce);
    color: white;
    border-color: #8b5cf6;
    box-shadow: 0 8px 18px rgba(99,102,241,0.3);
    transform: translateY(-2px);
}

/* Welcome Cards */
.welcome-card {
    background: linear-gradient(145deg, #ffffff, #f5f3ff);
    border: 1px solid #e5ddff;
    border-radius: 22px;
    padding: 25px 18px;
    text-align: center;
    margin-bottom: 15px;
    min-height: 135px;
    box-shadow: 0 8px 25px rgba(99,102,241,0.08);
    transition: all 0.3s ease;
}

.welcome-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 14px 30px rgba(99,102,241,0.17);
    border-color: #a78bfa;
}

.welcome-card h3 {
    color: #6d28d9;
    font-size: 21px;
    font-weight: 700;
}

.welcome-card p {
    color: #77749b;
    font-size: 14px;
    line-height: 1.6;
}

/* Metrics */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #ffffff, #f5f3ff);
    padding: 15px;
    border-radius: 15px;
    border: 1px solid #e5ddff;
    box-shadow: 0 4px 15px rgba(99,102,241,0.07);
}

/* Dividers */
.stApp hr {
    border-color: #ddd6fe;
    margin-top: 20px;
    margin-bottom: 20px;
}

/* Footer */
.footer {
    text-align: center;
    color: #77749b;
    font-size: 13px;
    padding: 25px 10px;
    margin-top: 30px;
    border-top: 1px solid #ddd6fe;
}

/* Spinner */
.stSpinner > div {
    border-top-color: #8b5cf6 !important;
}

/* Mobile Responsive */
@media screen and (max-width: 768px) {

    .main-title {
        font-size: 30px;
    }

    .subtitle {
        font-size: 13px;
    }

    .welcome-card {
        padding: 15px 10px;
        min-height: 110px;
    }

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
        "<h2 style='text-align:center;color:#4338ca;'>"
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
