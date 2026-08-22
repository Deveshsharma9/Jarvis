import streamlit as st
import google.generativeai as genai
import streamlit.components.v1 as components

st.set_page_config(page_title="JARVIS OS", page_icon="🟠", layout="wide")

# Movie-Accurate Orange Hologram Theme
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@500;700&display=swap');
    
    .stApp {
        background-color: #030200;
        color: #FF8C00;
        font-family: 'Rajdhani', sans-serif;
    }
    
    .title-container {
        text-align: center;
        padding: 10px;
        margin-bottom: 5px;
    }
    
    .title {
        font-family: 'Orbitron', sans-serif;
        font-size: 2.8rem;
        font-weight: 900;
        letter-spacing: 6px;
        color: #FF8C00;
        text-shadow: 0 0 10px #FF8C00, 0 0 25px #FF4500, 0 0 45px #FF0000;
        margin: 0;
    }
    
    .subtitle {
        font-size: 1rem;
        color: #FFA500;
        letter-spacing: 4px;
        font-weight: 700;
        margin-top: 5px;
    }
    
    .stTextInput > div > div > input {
        background-color: rgba(20, 10, 0, 0.8) !important;
        color: #FF8C00 !important;
        border: 1px solid #FF8C00 !important;
        border-radius: 8px !important;
        box-shadow: 0 0 15px rgba(255, 140, 0, 0.3) !important;
    }
    
    [data-testid="stChatMessage"] {
        background: rgba(30, 15, 0, 0.6);
        border: 1px solid rgba(255, 140, 0, 0.3);
        border-radius: 12px;
        box-shadow: 0 0 15px rgba(255, 140, 0, 0.1);
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# MCU Orange Hologram Canvas Widget
hologram_canvas = """
<div style="display: flex; justify-content: center; align-items: center; margin-bottom: 10px;">
    <canvas id="jarvisOrb" width="280" height="280"></canvas>
</div>
<script>
    const canvas = document.getElementById('jarvisOrb');
    const ctx = canvas.getContext('2d');
    let angle = 0;

    function drawHologram() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        const centerX = canvas.width / 2;
        const centerY = canvas.height / 2;

        // Outer Glowing Ring
        ctx.beginPath();
        ctx.arc(centerX, centerY, 120, 0, Math.PI * 2);
        ctx.strokeStyle = 'rgba(255, 140, 0, 0.2)';
        ctx.lineWidth = 2;
        ctx.stroke();

        // Rotating Arc Segment 1
        ctx.save();
        ctx.translate(centerX, centerY);
        ctx.rotate(angle);
        ctx.beginPath();
        ctx.arc(0, 0, 100, 0, Math.PI * 1.2);
        ctx.strokeStyle = '#FF8C00';
        ctx.lineWidth = 4;
        ctx.shadowBlur = 15;
        ctx.shadowColor = '#FF4500';
        ctx.stroke();
        ctx.restore();

        // Rotating Arc Segment 2 (Reverse)
        ctx.save();
        ctx.translate(centerX, centerY);
        ctx.rotate(-angle * 1.5);
        ctx.beginPath();
        ctx.arc(0, 0, 80, 0, Math.PI * 0.8);
        ctx.strokeStyle = '#FFA500';
        ctx.lineWidth = 3;
        ctx.shadowBlur = 12;
        ctx.shadowColor = '#FF8C00';
        ctx.stroke();
        ctx.restore();

        // Inner Pulsing Core
        ctx.beginPath();
        ctx.arc(centerX, centerY, 30 + Math.sin(angle * 3) * 5, 0, Math.PI * 2);
        ctx.fillStyle = '#FFD700';
        ctx.shadowBlur = 25;
        ctx.shadowColor = '#FF4500';
        ctx.fill();

        angle += 0.02;
        requestAnimationFrame(drawHologram);
    }
    drawHologram();
</script>
"""

# Header Display
st.markdown("""
    <div class="title-container">
        <h1 class="title">J.A.R.V.I.S</h1>
        <div class="subtitle">MARK-85 HUD AI SYSTEM</div>
    </div>
""", unsafe_allow_html=True)

# Render Animated Hologram Orb
components.html(hologram_canvas, height=290)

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

# Safe Secrets Retrieval Logic
API_KEY = None
try:
    if "GEMINI_API_KEY" in st.secrets:
        API_KEY = st.secrets["GEMINI_API_KEY"]
    else:
        for key in st.secrets:
            if "api" in key.lower() or "gemini" in key.lower():
                API_KEY = st.secrets[key]
                break
except Exception:
    pass

if not API_KEY:
    st.error("⚠️ API Key not detected in Streamlit Secrets. Please check your Secrets configuration.")
    st.stop()

genai.configure(api_key=API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

if "messages" not in st.session_state:
    st.session_state.messages = []

# Command Input Box
user_query = st.chat_input("Initiate vocal or text command, Boss...")

if user_query:
    st.session_state.messages.append({"role": "user", "content": user_query})
    
    prompt = f"You are JARVIS, Tony Stark's iconic male AI assistant. Respond to Devesh strictly as 'Boss'. Keep response under 2-3 sentences, direct, witty, confident, highly intelligent, and masculine in tone. Query: {user_query}"
    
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

# Male Voice Output Script
if st.session_state.messages and st.session_state.messages[-1]["role"] == "assistant":
    last_reply = st.session_state.messages[-1]["content"].replace("'", "\\'").replace("\n", " ")
    
    tts_code = f"""
    <script>
        function speakJarvis() {{
            window.speechSynthesis.cancel();
            var msg = new SpeechSynthesisUtterance('{last_reply}');
            msg.rate = 1.0;
            msg.pitch = 0.8;
            
            var voices = window.speechSynthesis.getVoices();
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
    
