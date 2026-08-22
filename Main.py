import streamlit as st
import google.generativeai as genai
import streamlit.components.v1 as components
from PIL import Image
import io

st.set_page_config(page_title="JARVIS HUD", page_icon="🖥️", layout="wide")

# HUD Styles
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@500;700&display=swap');
    .stApp { background-color: #030811; color: #00F2FF; font-family: 'Rajdhani', sans-serif; }
    .header-text { font-family: 'Orbitron', sans-serif; text-align: center; color: #00F2FF; text-shadow: 0 0 15px #00F2FF; }
    .hud-panel { background: rgba(0, 20, 40, 0.6); border: 1px solid #00F2FF; border-radius: 8px; padding: 15px; }
    .hud-title { font-family: 'Orbitron', sans-serif; color: #00FFAA; border-bottom: 1px solid #00FFAA; margin-bottom: 10px; }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='header-text'>⚡ J.A.R.V.I.S | MULTIMODAL CORE ⚡</h1>", unsafe_allow_html=True)

# Authentication logic
if "authenticated" not in st.session_state: st.session_state.authenticated = False
if not st.session_state.authenticated:
    passcode = st.text_input("SYSTEM ACCESS CODE:", type="password")
    if st.button("INITIALIZE"):
        if passcode == "boss123":
            st.session_state.authenticated = True
            st.rerun()
    st.stop()

# API Init
API_KEY = next((str(st.secrets[k]).strip().strip('"') for k in st.secrets if "gemini" in k.lower() or "api" in k.lower()), None)
if not API_KEY:
    st.error("⚠️ API Key not found!")
    st.stop()
genai.configure(api_key=API_KEY)

# --- Sidebar File Upload (Tactical Data Ingestion) ---
with st.sidebar:
    st.markdown("### 📡 Tactical Data Ingestion")
    uploaded_file = st.file_uploader("Upload Image/PDF, Boss...", type=['jpg', 'jpeg', 'png', 'pdf'])

# Voice Logic (Same as before)
voice_component = """
<button id="micBtn" onclick="startDictation()" style="background: #00F2FF; border-radius: 30px; padding: 10px 20px; font-weight: bold; cursor: pointer;">🔴 TAP TO SPEAK</button>
<script>
function startDictation() {
    var recognition = new webkitSpeechRecognition();
    recognition.onresult = function(e) {
        var transcript = e.results[0][0].transcript;
        var inputs = window.parent.document.querySelectorAll('input[type="text"]');
        for(var i=0; i<inputs.length; i++) {
            if(inputs[i].placeholder.includes("command")) {
                inputs[i].value = transcript;
                inputs[i].dispatchEvent(new Event('input', { bubbles: true }));
            }
        }
    };
    recognition.start();
}
</script>
"""
components.html(voice_component, height=60)

user_query = st.chat_input("Command or Analyze File, Boss...")

if user_query:
    with st.spinner("Analyzing Data Stream..."):
        model = genai.GenerativeModel('gemini-1.5-flash')
        
        # Prepare inputs
        inputs = [user_query]
        if uploaded_file:
            if uploaded_file.type.startswith('image'):
                img = Image.open(uploaded_file)
                inputs.append(img)
            else:
                inputs.append(f"File attached: {uploaded_file.name}. Please process the content.")
        
        response = model.generate_content(inputs)
        
        # Display results in HUD
        st.markdown(f"<div class='hud-panel'><div class='hud-title'>ANALYSIS REPORT</div>{response.text}</div>", unsafe_allow_html=True)
        
