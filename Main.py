import streamlit as st
import google.generativeai as genai
import streamlit.components.v1 as components
from PIL import Image

st.set_page_config(page_title="JARVIS HUD", page_icon="🖥️", layout="wide")

# Matrix Effect + HUD Aesthetics
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700&family=Rajdhani:wght@500;700&display=swap');
    
    /* Background Canvas */
    #matrix-canvas { position: fixed; top: 0; left: 0; width: 100%; height: 100%; z-index: -1; }
    
    .stApp { background: transparent !important; }
    .hud-panel { background: rgba(0, 10, 20, 0.85); border: 1px solid #00F2FF; padding: 15px; border-radius: 8px; box-shadow: 0 0 15px rgba(0,242,255,0.2); }
    .hud-title { font-family: 'Orbitron', sans-serif; color: #00FFAA; border-bottom: 1px solid #00FFAA; margin-bottom: 10px; font-size: 1.1rem; }
    </style>

    <canvas id="matrix-canvas"></canvas>
    <script>
        const canvas = document.getElementById('matrix-canvas');
        const ctx = canvas.getContext('2d');
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
        const matrix = "01ABCDEFGHIJKLMNOPQRSTUVWXYZ";
        const fontSize = 16;
        const columns = canvas.width / fontSize;
        const drops = [];
        for(let x = 0; x < columns; x++) drops[x] = 1;
        function draw() {
            ctx.fillStyle = "rgba(0, 0, 0, 0.05)";
            ctx.fillRect(0, 0, canvas.width, canvas.height);
            ctx.fillStyle = "#0F0";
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

st.markdown("<h1 style='text-align: center; color: #00F2FF; font-family: Orbitron; text-shadow: 0 0 10px #00F2FF;'>⚡ J.A.R.V.I.S | MARK-85 ACTIVE ⚡</h1>", unsafe_allow_html=True)

# Smart Key Resolver
API_KEY = None
if "GEMINI_API_KEY" in st.secrets:
    API_KEY = str(st.secrets["GEMINI_API_KEY"]).strip().replace('"', '').replace("'", "")
else:
    for key in st.secrets:
        if "gemini" in key.lower() or "api" in key.lower():
            API_KEY = str(st.secrets[key]).strip().replace('"', '').replace("'", "")
            break

if not API_KEY:
    with st.sidebar:
        st.error("🔑 API Key Required!")
        API_KEY = st.text_input("Manual Key Entry:", type="password")

if API_KEY:
    try:
        genai.configure(api_key=API_KEY)
        with st.sidebar:
            st.markdown("### 📡 Tactical Data Ingestion")
            uploaded_file = st.file_uploader("Upload Image/PDF, Boss...", type=['jpg', 'jpeg', 'png', 'pdf'])
        
        # Voice Integration
        components.html("""
            <div style="text-align: center;"><button id="micBtn" onclick="startDictation()" style="background:#00F2FF; border:none; padding:10px 20px; border-radius:20px; font-weight:bold; cursor:pointer;">🔴 TAP TO SPEAK</button></div>
            <script>
            function startDictation() {
                var rec = new webkitSpeechRecognition();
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
            </script>
        """, height=60)

        user_query = st.chat_input("Command or Analyze File, Boss...")

        if user_query:
            with st.spinner("Executing Protocol..."):
                model = genai.GenerativeModel('gemini-1.5-flash')
                inputs = [user_query]
                if uploaded_file and uploaded_file.type.startswith('image'):
                    inputs.append(Image.open(uploaded_file))
                
                response = model.generate_content(inputs)
                st.markdown(f"<div class='hud-panel'><div class='hud-title'>01 // JARVIS RESPONSE</div>{response.text}</div>", unsafe_allow_html=True)
                
                # TTS
                clean_speech = response.text.replace("'", "\\'").replace("\n", " ")[:200]
                components.html(f"<script>window.speechSynthesis.speak(new SpeechSynthesisUtterance('{clean_speech}'));</script>", height=0)
    except Exception as e:
        st.error(f"System Error: {str(e)}")
else:
    st.info("⚠️ Please save 'GEMINI_API_KEY' in Secrets for seamless operation.")
                
