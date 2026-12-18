import streamlit as st

from transcript import get_transcript
from chunk import split_transcript
from vec_store import create_vector_store
from retrive import get_retriever
from llm import generate_response


st.set_page_config(
    page_title="YouTube Chatbot",
    page_icon="🎬"
)

st.title("🎬 YouTube Chatbot")

# Initialize session state
if "retriever" not in st.session_state:
    st.session_state.retriever = None

if "messages" not in st.session_state:
    st.session_state.messages = []


# Video indexing pipeline
url = st.text_input("Enter YouTube URL")

if st.button("Load Video"):

    try:
        with st.spinner("Processing video..."):

            transcript = get_transcript(url)

            chunks = split_transcript(transcript)

            vector_store = create_vector_store(chunks)

            st.session_state.retriever = get_retriever(
                vector_store
            )

            st.session_state.messages = []

        st.success("Video loaded successfully!")

    except Exception as e:
        st.error(f"Video processing failed: {type(e).__name__}")


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Retrieval and generation pipeline
query = st.chat_input(
    "Ask anything about the video",
    disabled=st.session_state.retriever is None
)

if query:

    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    with st.chat_message("user"):
        st.markdown(query)

    with st.chat_message("assistant"):

        try:
            with st.spinner("Thinking..."):

                docs = st.session_state.retriever.invoke(query)

                context = "\n\n".join(
                    doc.page_content for doc in docs
                )

                answer = generate_response(query, context)

            st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:
            st.error(f"Generation failed: {type(e).__name__}")