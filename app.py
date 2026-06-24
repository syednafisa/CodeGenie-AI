import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
st.set_page_config(
    page_title="CodeGenie AI",
    page_icon="🤖"
)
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

                if task == "Generate Code":
                    system_prompt = """
                    You are a coding assistant.

                    Generate clean and efficient code.
                    Add comments where necessary.
                    Briefly explain the logic.
                    """

                elif task == "Explain Code":
                    system_prompt = """
                    You are a programming tutor.

                    Explain the code step-by-step.
                    Use simple beginner-friendly language.
                    Mention time complexity if applicable.
                    """

                elif task == "Debug Code":
                    system_prompt = """
                    You are a debugging expert.

                    Identify bugs in the code.
                    Explain why they occur.
                    Provide the corrected version.
                    """

                elif task == "Optimize Code":
                    system_prompt = """
                    You are a software optimization expert.

                    Improve the performance and readability of the code.
                    Explain all optimizations made.
                    Mention complexity improvements if possible.
                    """

                response = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {
                            "role": "system",
                            "content": system_prompt
                        },
                        {
                            "role": "user",
                            "content": user_input
                        }
                    ]
                )

                answer = response.choices[0].message.content

                st.subheader(f"🤖 {task} Result")

                if task == "Generate Code":
                    st.code(answer)

                else:
                    st.markdown(answer)

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please enter a prompt.")
