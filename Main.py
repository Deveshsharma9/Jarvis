import streamlit as st
import google.generativeai as genai
import streamlit.components.v1 as components

st.set_page_config(page_title="JARVIS OS", page_icon="🌐", layout="wide")

# High-Tech Futuristic HUD Styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@500;700&display=swap');
    
    .stApp {
        background: radial-gradient(circle at center, #0B192C 0%, #020712 100%);
        color: #00F0FF;
        font-family: 'Rajdhani', sans-serif;
    }
    
    /* Glowing Title Effect */
    .title-container {
        text-align: center;
        padding: 20px;
        margin-bottom: 20px;
        background: rgba(0, 240, 255, 0.03);
        border: 1px solid rgba(0, 240, 255, 0.2);
        border-radius: 15px;
        box-shadow: 0 0 20px rgba(0, 240, 255, 0.15), inset 0 0 15px rgba(0, 240, 255, 0.05);
    }
    
    .title {
        font-family: 'Orbitron', sans-serif;
        font-size: 3rem;
        font-weight: 900;
        letter-spacing: 5px;
        color: #00F0FF;
        text-shadow: 0 0 10px #00F0FF, 0 0 20px #00F0FF, 0 0 40px #00A3FF;
        margin: 0;
    }
    
    .subtitle {
        font-size: 1.1rem;
        color: #7000FF;
        letter-spacing: 3px;
        font-weight: 700;
        margin-top: 5px;
    }
    
    /* Holographic Status Badge */
    .status-badge {
        display: inline-block;
        padding: 5px 15px;
        background: rgba(0, 255, 170, 0.1);
        border: 1px solid #00FFAA;
        border-radius: 20px;
        color: #00FFAA;
        font-size: 0.9rem;
        font-weight: bold;
        text-shadow: 0 0 8px #00FFAA;
        margin-top: 10px;
    }
    
    /* Input Box Customization */
    .stTextInput > div > div > input {
        background-color: rgba(6, 20, 40, 0.8) !important;
        color: #00F0FF !important;
        border: 1px solid #00F0FF !important;
        border-radius: 8px !important;
        box-shadow: 0 0 10px rgba(0, 240, 255, 0.2) !important;
    }
    
    /* Chat Bubble Enhancements */
    [data-testid="stChatMessage"] {
        background: rgba(8, 28, 54, 0.6);
        border: 1px solid rgba(0, 240, 255, 0.2);
        border-radius: 12px;
        box-shadow: 0 0 15px rgba(0, 240, 255, 0.05);
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# Main Visual Header
st.markdown("""
    <div class="title-container">
        <h1 class="title">⚡ J.A.R.V.I.S ⚡</h1>
        <div class="subtitle">MARK-85 TACTICAL INTERFACE</div>
        <div class="status-badge">● SYSTEM ONLINE | MALE AI CORE</div>
    </div>
""", unsafe_allow_html=True)

# Security Passcode
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    passcode = st.text_input("ENTER CLEARANCE CODE:", type="password")
    if st.button("AUTHENTICATE"):
        if passcode == "boss123":
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("ACCESS DENIED: INVALID CLEARANCE")
    st.stop()

# PERMANENT API KEY SETTING
API_KEY = "AAPKI_GEMINI_API_KEY_YAHAN_PASTE_KAREIN"

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

if "messages" not in st.session_state:
    st.session_state.messages = []

# Command Input Box
user_query = st.chat_input("Initiate vocal or text command, Boss...")

if user_query:
    st.session_state.messages.append({"role": "user", "content": user_query})
    
    prompt = f"You are JARVIS, Tony Stark's sophisticated male AI assistant. Respond to Devesh strictly as 'Boss'. Keep response under 2-3 sentences, direct, witty, confident, highly intelligent, and masculine in tone. Query: {user_query}"
    
    try:
        response = model.generate_content(prompt)
        reply = response.text
    except Exception as e:
        reply = f"System Failure, Boss: {str(e)}"

    st.session_state.messages.append({"role": "assistant", "content": reply})

# Display Chat Stream
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# High-Tech Deep Male Voice Output Script
if st.session_state.messages and st.session_state.messages[-1]["role"] == "assistant":
    last_reply = st.session_state.messages[-1]["content"].replace("'", "\\'").replace("\n", " ")
    
    tts_code = f"""
    <script>
        function speakJarvis() {{
            window.speechSynthesis.cancel();
            var msg = new SpeechSynthesisUtterance('{last_reply}');
            msg.rate = 1.0;
            msg.pitch = 0.8; // Deep Male Pitch
            
            var voices = window.speechSynthesis.getVoices();
            // Search for English Male Voice Core
            var maleVoice = voices.find(v => v.lang.includes('en') && (v.name.includes('Male') || v.name.includes('David') || v.name.includes('Google US English') || v.name.includes('Guy')));
            
            if (maleVoice) {{
                msg.voice = maleVoice;
            }}
            
            window.speechSynthesis.speak(msg);
        }}
        
        if (speechSynthesis.getVoices().length !== 0) {{
            speakJarvis();
        }} else {{
            speechSynthesis.onvoiceschanged = speakJarvis;
        }}
    </script>
    """
    components.html(tts_code, height=0)
    
