import streamlit as st
import google.generativeai as genai
import streamlit.components.v1 as components
import time

st.set_page_config(page_title="JARVIS HUD", page_icon="🖥️", layout="wide")

# Futuristic Cyberpunk HUD Styling
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@500;700&display=swap');
    
    .stApp { background-color: #050505; color: #00F2FF; font-family: 'Rajdhani', sans-serif; }
    
    /* HUD Data Panels */
    .data-panel {
        background: rgba(0, 20, 30, 0.7);
        border: 1px solid #00F2FF;
        border-radius: 5px;
        padding: 15px;
        box-shadow: 0 0 10px rgba(0, 242, 255, 0.2);
        margin-bottom: 10px;
    }
    
    .header-text {
        font-family: 'Orbitron', sans-serif;
        text-align: center;
        text-shadow: 0 0 10px #00F2FF;
        letter-spacing: 5px;
    }
    
    .stTextInput > div > div > input {
        background: rgba(0, 10, 20, 0.9) !important;
        border: 1px solid #00F2FF !important;
        color: #00F2FF !important;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("<h1 class='header-text'>⚡ J.A.R.V.I.S | DATA ANALYSIS CORE ⚡</h1>", unsafe_allow_html=True)

# Passcode
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    passcode = st.text_input("SYSTEM ACCESS CODE:", type="password")
    if st.button("INITIALIZE"):
        if passcode == "boss123":
            st.session_state.authenticated = True
            st.rerun()
    st.stop()

# API Init
API_KEY = st.secrets.get("GEMINI_API_KEY")
if not API_KEY:
    st.error("API KEY MISSING!")
    st.stop()
genai.configure(api_key=API_KEY)

# Query Handling
user_query = st.chat_input("Input command, Boss...")

if user_query:
    with st.spinner("Analyzing Data..."):
        # The PROMPT Engineering for Breakdown
        prompt = f"""
        Analyze '{user_query}' as JARVIS AI. Break it into 3 parts:
        1. [CORE CONCEPT]: The technical essence.
        2. [DATA STREAMS]: Detailed facts/breakdown points.
        3. [SYSTEM STATUS/IMPACT]: Summary or conclusion.
        Keep it professional, direct, and witty.
        """
        
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        text = response.text
        
        # Simple parsing based on sections
        parts = text.split("2. [DATA STREAMS]:")
        core = parts[0].replace("1. [CORE CONCEPT]:", "")
        rest = parts[1].split("3. [SYSTEM STATUS/IMPACT]:")
        data_streams = rest[0]
        impact = rest[1]

        # HUD LAYOUT
        st.success("Analysis Complete")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("<div class='data-panel'><h3>CORE CONCEPT</h3>" + core + "</div>", unsafe_allow_html=True)
        with col2:
            st.markdown("<div class='data-panel'><h3>DATA STREAMS</h3>" + data_streams + "</div>", unsafe_allow_html=True)
        with col3:
            st.markdown("<div class='data-panel'><h3>IMPACT</h3>" + impact + "</div>", unsafe_allow_html=True)

        # Voice output
        last_reply = text.replace("'", "\\'").replace("\n", " ")
        components.html(f"""<script>
            var msg = new SpeechSynthesisUtterance('{last_reply[:300]}...');
            msg.pitch = 0.7;
            window.speechSynthesis.speak(msg);
        </script>""", height=0)
        
