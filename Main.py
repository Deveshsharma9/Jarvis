import streamlit as st
import google.generativeai as genai
import streamlit.components.v1 as components
from PIL import Image

# ... (Matrix and HUD Styles same as before) ...
# ... (Keep all existing styles and imports) ...

# Clean Key Setup
API_KEY = None
if "GEMINI_API_KEY" in st.secrets:
    API_KEY = str(st.secrets["GEMINI_API_KEY"]).strip().replace('"', '').replace("'", "")

if API_KEY:
    genai.configure(api_key=API_KEY)
    
    # --- MODEL FIX HERE ---
    # Using 'gemini-1.5-flash' explicitly, if this 404s, try 'gemini-pro'
    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
    except:
        model = genai.GenerativeModel('gemini-pro') 
    # ----------------------

    user_query = st.chat_input("Command or Analyze File, Boss...")

    if user_query:
        with st.spinner("Executing Protocol..."):
            try:
                inputs = [user_query]
                # ... (File handling logic) ...
                
                response = model.generate_content(inputs)
                st.markdown(f"<div class='hud-panel'>{response.text}</div>", unsafe_allow_html=True)
            except Exception as e:
                st.error(f"Execution Error: {str(e)}")
                
