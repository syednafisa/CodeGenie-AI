import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()
st.markdown("""
<style>

.main {
    background-color: #0E1117;
}

.stButton button {
    width: 100%;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)
st.sidebar.title("⚙️ Features")

task = st.sidebar.selectbox(
    "Choose Task",
    [
        "Generate Code",
        "Explain Code",
        "Debug Code",
        "Optimize Code"
    ]
)
st.set_page_config(
    page_title="CodeGenie AI",
    page_icon="🤖"
)

st.title("🤖 CodeGenie AI")

st.markdown("""
### Your Personal Coding Assistant

✨ Generate Code  
🐞 Debug Programs  
📖 Explain Concepts  
⚡ Optimize Performance

---
""")

user_input = st.text_area(
    "💬 Enter your coding query",
    placeholder="Example: Write a Python program to sort a list",
    height=250
)

if st.button("🚀 Generate Response"):

    if user_input.strip():

        with st.spinner("Generating response..."):

            try:
                response = client.chat.completions.create(
                   model="llama-3.3-70b-versatile",
                    messages=[
                        {
                            "role": "system",
                            "content": """
                            You are CodeGenie AI.

                            Help users:
                            - Generate code
                            - Explain code
                            - Debug code
                            - Optimize code

                            Provide clean and beginner-friendly explanations.
                            """
                        },
                        {
                            "role": "user",
                            "content": user_input
                        }
                    ]
                )

                answer = response.choices[0].message.content

                st.subheader("🤖 AI Response")
                st.code(answer, language="python")

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please enter a prompt.")