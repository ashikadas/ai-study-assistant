

import streamlit as st
import requests
from youtube_transcript_api import YouTubeTranscriptApi

# ------------------ CONFIG ------------------
st.set_page_config(page_title="AI Study Assistant", page_icon="📚")

st.title("📚 study with ai")

# 🔑 API Key (PUT YOUR KEY HERE)


API_KEY = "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"

# ------------------ SESSION HISTORY ------------------
if "history" not in st.session_state:
    st.session_state.history = []

# ------------------ AI FUNCTION ------------------
def get_ai_response(question):
    url = "https://openrouter.ai/api/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    MODEL_NAME = "meta-llama/llama-3-8b-instruct"

    data = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "user", "content": question}
        ]
    }
    
    response = requests.post(url, headers=headers, json=data)
    result = response.json()

    if "choices" in result:
        return result["choices"][0]["message"]["content"]
    else:
        return "Error: " + str(result)

# ------------------ SIDEBAR ------------------
st.sidebar.title("📌 Features")

option = st.sidebar.radio(
    "Choose what you want:",
    ["💬 Ask Question", "📄 Explain File", "🎥 YouTube Notes"],
    key="menu"
)

# 🕘 History
st.sidebar.subheader("🕘 History")

if st.session_state.history:
    for i, (q, a) in enumerate(st.session_state.history[::-1]):
        st.sidebar.write(f"Q{i+1}: {q[:30]}...")

if st.sidebar.button("Clear History"):
    st.session_state.history = []

# ------------------ FEATURE 1 ------------------
if option == "💬 Ask Question":
    st.subheader("💬 Ask Anything")

    user_input = st.text_input("Enter your question:")

    if user_input:
        with st.spinner("🤖 Thinking..."):
            answer = get_ai_response(user_input)
            st.session_state.history.append((user_input, answer))
            st.success(answer)

# ------------------ FEATURE 2 ------------------
elif option == "📄 Explain File":
    st.subheader("📄 Upload File")

    uploaded_file = st.file_uploader("Upload a .txt file")

    if uploaded_file:
        content = uploaded_file.read().decode("utf-8")

        st.write("Preview:")
        st.write(content[:500])

        if st.button("Explain File"):
            with st.spinner("🤖 Explaining..."):
                prompt = f"Explain this in simple words:\n{content}"
                answer = get_ai_response(prompt)
                st.session_state.history.append(("File", answer))
                st.success(answer)

# ------------------ FEATURE 3 ------------------
elif option == "🎥 YouTube Notes":
    st.subheader("🎥 YouTube to Notes")

    yt_link = st.text_input("Paste YouTube link")

    text = ""

    if yt_link:
        try:
            if "v=" in yt_link:
                video_id = yt_link.split("v=")[1].split("&")[0]
                transcript = YouTubeTranscriptApi.get_transcript(video_id)
                text = " ".join([i["text"] for i in transcript])
                st.success("Transcript loaded")
            else:
                st.warning("Invalid link")

        except:
            st.warning("Transcript not available")
            text = st.text_area("Enter topic manually:")

    if text:
        if st.button("Generate Notes"):
            with st.spinner("🤖 Generating..."):
                prompt = f"Create short notes:\n{text[:3000]}"
                answer = get_ai_response(prompt)
                st.session_state.history.append(("YouTube", answer))
                st.success(answer)

# ------------------ FULL HISTORY ------------------
st.subheader("📜 Full History")

if st.session_state.history:
    for i, (q, a) in enumerate(st.session_state.history):
        st.write(f"Q{i+1}: {q}")
        st.write(f"A{i+1}: {a}")
        st.write("---")


 

 
 
 
 
 
 
 

 
 






























    

    

 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 




 
 
 