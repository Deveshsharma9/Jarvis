import streamlit as st
import google.generativeai as genai
import streamlit.components.v1 as components
from PIL import Image

st.set_page_config(page_title="JARVIS HUD", page_icon="🖥️", layout="wide")

# Matrix Effect + Cyberpunk HUD Visuals
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Rajdhani:wght@500;700&display=swap');
    
    #matrix-canvas { position: fixed; top: 0; left: 0; width: 100%; height: 100%; z-index: -1; }
    .stApp { background: transparent !important; }
    
    .header-text {
        font-family: 'Orbitron', sans-serif;
        text-align: center;
        color: #00F2FF;
        text-shadow: 0 0 15px #00F2FF, 0 0 30px #0088FF;
        letter-spacing: 5px;
        margin-bottom: 20px;
    }
    
    .hud-panel {
        background: rgba(0, 15, 30, 0.88);
        border: 1px solid #00F2FF;
        border-radius: 8px;
        padding: 15px;
        box-shadow: 0 0 15px rgba(0, 242, 255, 0.25);
        margin-bottom: 15px;
    }
    
    .hud-title {
        font-family: 'Orbitron', sans-serif;
        color: #00FFAA;
        font-size: 1.1rem;
        border-bottom: 1px solid #00FFAA;
        padding-bottom: 5px;
        margin-bottom: 10px;
        letter-spacing: 2px;
    }
    </style>

    <canvas id="matrix-canvas"></canvas>
    <script>
        const canvas = document.getElementById('matrix-canvas');
        const ctx = canvas.getContext('2d');
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
        const matrix = "01010101JARVIS";
        const fontSize = 16;
        const columns = canvas.width / fontSize;
        const drops = [];
        for(let x = 0; x < columns; x++) drops[x] = 1;
        function draw() {
            ctx.fillStyle = "rgba(0, 0, 0, 0.05)";
            ctx.fillRect(0, 0, canvas.width, canvas.height);
            ctx.fillStyle = "#00F2FF";
            ctx.font = fontSize + "px monospace";
            for(let i = 0; i < drops.length; i++) {
                const text = matrix.charAt(Math.floor(Math.random() * matrix.length));
                ctx.fillText(text, i * fontSize, drops[i] * fontSize);
                if(drops[i] * fontSize > canvas.height && Math.random() > 0.975) drops[i] = 0;
                drops[i]++;
            }
        }
        setInterval(draw, 35);
    </script>
""", unsafe_allow_html=True)

st.markdown("<h1 class='header-text'>⚡ J.A.R.V.I.S | MARK-85 HUD ⚡</h1>", unsafe_allow_html=True)

# Strict Safe Key Cleaning
API_KEY = None
try:
    if "GEMINI_API_KEY" in st.secrets:
        raw_key = str(st.secrets["GEMINI_API_KEY"])
        API_KEY = raw_key.strip().strip('"').strip("'")
except Exception:
    pass

with st.sidebar:
    st.markdown("### 🔑 API Core Status")
    if not API_KEY:
        API_KEY = st.text_input("Enter API Key Manually:", type="password")
    else:
        st.success("API Key Authenticated via Secrets!")

    st.markdown("---")
    st.markdown("### 📡 Tactical Data Ingestion")
    uploaded_file = st.file_uploader("Upload Image/PDF, Boss...", type=['jpg', 'jpeg', 'png', 'pdf'])

if not API_KEY:
    st.error("⚠️ Secrets Key Unauthenticated! Enter Key in Sidebar or update Streamlit Secrets.")
    st.stop()

# Clean Configure
genai.configure(api_key=API_KEY)

# Voice Recognition Module
components.html("""
    <div style="text-align: center; margin-bottom: 10px;">
        <button id="micBtn" onclick="startDictation()" style="
            background: radial-gradient(circle, #00F2FF 0%, #0088FF 100%);
            color: #000;
            padding: 12px 30px;
            border-radius: 25px;
            font-family: 'Orbitron', sans-serif;
            font-weight: bold;
            border: none;
            cursor: pointer;
            box-shadow: 0 0 15px #00F2FF;">
            🔴 TAP TO SPEAK TO JARVIS
        </button>
    </div>
    <script>
    function startDictation() {
        if (window.hasOwnProperty('webkitSpeechRecognition')) {
            var rec = new webkitSpeechRecognition();
            rec.continuous = false;
            rec.lang = "en-US";
            rec.onresult = function(e) {
                var transcript = e.results[0][0].transcript;
                var inputs = window.parent.document.querySelectorAll('input[type="text"]');
                for(var i=0; i<inputs.length; i++) {
                    if(inputs[i].placeholder.includes("Command") || inputs[i].placeholder.includes("Analyze")) {
                        inputs[i].value = transcript;
                        inputs[i].dispatchEvent(new Event('input', { bubbles: true }));
                        break;
                    }
                }
            };
            rec.start();
        }
    }
    </script>
""", height=60)

user_query = st.chat_input("Command or Analyze File, Boss...")

if user_query:
    with st.spinner("Processing Data Streams..."):
        try:
            model = genai.GenerativeModel('gemini-1.5-flash')
            
            prompt = f"""
            You are JARVIS, Tony Stark's AI assistant. Address the user strictly as 'Boss'.
            Break down the topic into 3 technical sections:
            MODULE 1 - CORE ARCHITECTURE: Definition.
            MODULE 2 - TECHNICAL DECONSTRUCTION: Bullet points breakdown.
            MODULE 3 - STRATEGIC IMPACT: Conclusion or application.
            
            Query: {user_query}
            """
            
            inputs = [prompt]
            if uploaded_file and uploaded_file.type.startswith('image'):
                inputs.append(Image.open(uploaded_file))
                
            response = model.generate_content(inputs)
            full_text = response.text
            
            st.markdown(f"<div class='hud-panel'><div class='hud-title'>01 // JARVIS ANALYSIS REPORT</div>{full_text}</div>", unsafe_allow_html=True)

            # Deep Male Speech Synthesis
            clean_speech = full_text.replace("'", "\\'").replace("\n", " ")[:250]
            tts_code = f"""
            <script>
                window.speechSynthesis.cancel();
                var msg = new SpeechSynthesisUtterance('{clean_speech}');
                msg.pitch = 0.85;
                window.speechSynthesis.speak(msg);
            </script>
            """
            components.html(tts_code, height=0)

        except Exception as e:
            st.error(f"System Operational Error: {str(e)}")
            
