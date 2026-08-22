import streamlit as st
import requests

st.set_page_config(page_title="Jarvis AI", page_icon="🤖")

st.title("🤖 Jarvis AI")
st.write("Ask me anything!")

API_KEY = st.secrets["GEMINI_API_KEY"]

url = (
    "https://generativelanguage.googleapis.com/v1beta/"
    "models/gemini-3.6-flash:generateContent"
)

question = st.text_input("You:")

if st.button("Ask Jarvis"):
    if question:
        response = requests.post(
            url,
            headers={
                "Content-Type": "application/json",
                "X-goog-api-key": API_KEY
            },
            json={
                "contents": [
                    {
                        "parts": [
                            {"text": question}
                        ]
                    }
                ]
            }
        )

        data = response.json()

        try:
            answer = data["candidates"][0]["content"]["parts"][0]["text"]
            st.success("Jarvis:")
            st.write(answer)
        except Exception:
            st.error("Something went wrong.")
            st.write(data)
    else:
        st.warning("Please enter a question.")
