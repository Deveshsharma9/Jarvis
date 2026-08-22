import streamlit as st
import google.generativeai as genai
import streamlit.components.v1 as components

st.set_page_config(page_title="JARVIS AI", page_icon="🤖", layout="centered")

st.markdown("""
    <style>
    .stApp { background-color: #080B10; color: #00F0FF; }
    .title { text-align: center; color: #00F0FF; font-family: 'Trebuchet MS', sans-serif; font-size: 2.8rem; text-shadow: 0 0 10px #00F0FF; }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='title'>⚡ JARVIS AI SYSTEM ⚡</h1>", unsafe_allow_html=True)

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    passcode = st.text_input("Enter Clearance Code:", type="password")
    if st.button("Authenticate"):
        if passcode == "boss123":
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Access Denied")
    st.stop()

st.sidebar.title("System Core")
api_key = st.sidebar.text_input("Gemini API Key:", type="password")

if not api_key:
    st.warning("⚠️ API Key Required to Initialize Core.")
    st.stop()

genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-1.5-flash')

if "messages" not in st.session_state:
    st.session_state.messages = []

user_query = st.chat_input("Speak or Type command, Boss...")

if user_query:
    st.session_state.messages.append({"role": "user", "content": user_query})
    
    prompt = f"You are JARVIS, Tony Stark's elite AI. Respond to Devesh as 'Boss'. Keep response under 2-3 sentences, direct, witty, and highly intelligent. Query: {user_query}"
    
    try:
        response = model.generate_content(prompt)
        reply = response.text
    except Exception as e:
        reply = f"System Error, Boss: {str(e)}"

    st.session_state.messages.append({"role": "assistant", "content": reply})

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if st.session_state.messages and st.session_state.messages[-1]["role"] == "assistant":
    last_reply = st.session_state.messages[-1]["content"].replace("'", "\\'").replace("\n", " ")
    
    tts_code = f"""
    <script>
        var msg = new SpeechSynthesisUtterance('{last_reply}');
        msg.rate = 1.0;
        msg.pitch = 0.9;
        window.speechSynthesis.speak(msg);
    </script>
    """
    components.html(tts_code, height=0)
    
