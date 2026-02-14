import streamlit as st
from groq import Groq

st.markdown("""
    <style>
  
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background: linear-gradient(180deg, #1e1e2f 0%, #121212 100%) !important;
    }

  
    [data-testid="stChatMessage"] {
        background-color: #2b2b3d !important;
        border: 1px solid #3d3d5c !important;
        border-radius: 15px !important;
        color: white !important;
    }


    h1, h2, h3, p, span, .stMarkdown {
        color: #e0e0e0 !important;
    }

    .stChatInputContainer textarea {
        background-color: #2b2b3d !important;
        color: white !important;
        border: 1px solid #4a4a6a !important;
    }

   
    .footer {
        position: fixed;
        left: 0;
        bottom: 0;
        width: 100%;
        background-color: rgba(30, 30, 47, 0.95);
        color: #00d4ff; /* A nice neon blue for your name */
        text-align: center;
        padding: 8px;
        font-size: 13px;
        font-weight: bold;
        letter-spacing: 1px;
        z-index: 1000;
        border-top: 1px solid #00d4ff;
    }
    </style>
    
    <div class="footer">
        © 2026 JAIS RAJU | STUDENT WELLNESS AI | ALL RIGHTS RESERVED
    </div>
    """, unsafe_allow_html=True)

with st.sidebar:
    st.title("👤 Developer Info")
    st.info("This bot was designed and developed by **JAIS RAJU** to support student mental health.")
    st.divider()
    st.caption("⚠️ Disclaimer: This AI is for support only and not a replacement for professional therapy.")

with st.sidebar:
    st.header("🤝 About MyMate")
    st.write("""
    **MyMate** is designed to be a safe, anonymous space for students 
    to vent their frustrations and get instant, empathetic support.
    

    """)
    st.divider()
    if st.button("Reset Conversation"):
        st.session_state.messages = st.session_state.messages[:1] # Clears history except system prompt
        st.rerun()




# --- INITIAL SETUP ---
st.set_page_config(page_title="MindMate", page_icon="🫀")
st.title("MY MATE🫀")
st.markdown("### Your personal companion for stress-free student life.")


API_KEY = st.secrets["GROQ_API_KEY"]

try:
    client = Groq(api_key=API_KEY)
except Exception as e:
    st.error(f"Setup Error: {e}")

# --- AI BEHAVIOR SETTINGS ---
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system", 
            "content": (
                "You are MY MATE🫀, a helpful and empathetic student companion. "
                "Your creator and developer is JAIS RAJU "
                "Always introduce yourself as MyMate. If anyone asks who created you, "
                "mention JAIS RAJU with pride. Focus on being a friend who helps "
                "with exam stress and mental wellness."
            )
        }
        ]
# --- CHAT INTERFACE ---
# Display existing messages
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


if prompt := st.chat_input("I'm feeling a bit stressed..."):
   
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
           
            chat_completion = client.chat.completions.create(
                messages=st.session_state.messages,
                model="meta-llama/llama-4-scout-17b-16e-instruct",
            )
            response = chat_completion.choices[0].message.content
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
        except Exception as e:
            st.error(f"AI Error: {e}")
            st.info("Check if your API Key is correct!")