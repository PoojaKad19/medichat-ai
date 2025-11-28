"""Streamlit UI for MediChat AI Assistant."""
import os
import streamlit as st
from medichat_ai import MediChatPipeline

OLLAMA_HOST = os.getenv("MEDICHAT_OLLAMA_HOST", "http://localhost:11434")

st.set_page_config(page_title="MediChat AI", layout="wide", initial_sidebar_state="collapsed")

st.markdown(
    """
    <style>
        body { background: #0f172a; color: #e2e8f0; }
        .stApp { background: linear-gradient(135deg, #1f2933, #312e81, #9333ea); }
        .chat-card { background: rgba(15, 23, 42, 0.75); padding: 1.25rem; border-radius: 1.1rem; border: 1px solid rgba(148,163,184,0.25); }
        .section-title { font-size: 1.2rem; font-weight: 700; color: #fbcfe8; margin-bottom: 0.5rem; text-transform: uppercase; letter-spacing: 0.07em; }
        .badge { color: #fcd34d; font-weight: 600; }
        .upload-box { border: 2px dashed rgba(248, 113, 113, 0.45); padding: 1.2rem; border-radius: 1.2rem; background: rgba(15,23,42,0.6); text-align:center; color:#fed7aa; box-shadow:0 10px 35px rgba(15,23,42,0.4); }
        .note-preview { background: rgba(15,23,42,0.65); padding: 0.75rem 1rem; border-radius: 0.8rem; border:1px solid rgba(148,163,184,0.2); font-size:0.9rem; white-space:pre-wrap; color:#e5e9f5; }
    </style>
    """,
    unsafe_allow_html=True,
)

if "pipeline" not in st.session_state:
    st.session_state.pipeline = MediChatPipeline()
    st.session_state.history = []
    st.session_state.note_preview = "\n".join(st.session_state.pipeline.context[:8])
    st.session_state.note_name = "Sample clinical note"

if "note_preview" not in st.session_state:
    st.session_state.note_preview = "\n".join(st.session_state.pipeline.context[:8])
if "note_name" not in st.session_state:
    st.session_state.note_name = "Sample clinical note"

st.markdown(
    """
    <div style="text-align:center; padding: 1rem 0;">
        <h1 style="color:#f87171; font-weight:900; margin-bottom:0.25rem; text-shadow:0 6px 25px rgba(248,113,113,0.35);">MediChat – Talk to Clinical Notes</h1>
        <p style="color:#cbd5f5; font-weight:700; font-size:24px;">Talk to your Clinical data using local AI Model</p>
    </div>
    """,
    unsafe_allow_html=True,
)

left, chat_col, right = st.columns([1.1, 2, 1.1])

with left:
    st.image(
        "https://images.unsplash.com/photo-1526256262350-7da7584cf5eb?auto=format&fit=crop&w=600&q=80",
        caption="MediChat Assistant",
        use_container_width=True,
    )
    st.markdown('<div class="section-title" style="margin-top:1rem;">Upload Clinical Note</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="upload-box">Drag a TXT/CSV/JSON note or click below to upload</div>',
        unsafe_allow_html=True,
    )
    uploaded_file = st.file_uploader(
        "Drag or click to upload medical notes",
        type=["txt", "csv", "json"],
        label_visibility="collapsed",
        key="left_note_uploader",
    )
    if uploaded_file is not None:
        note_bytes = uploaded_file.getvalue()
        st.session_state.pipeline.load_bytes(note_bytes)
        st.session_state.note_name = uploaded_file.name or "Uploaded clinical note"
        st.session_state.note_preview = "\n".join(st.session_state.pipeline.context[:10])
        st.success(f"Loaded: {st.session_state.note_name}", icon="🩺")

with chat_col:
    st.markdown('<div class="section-title">Conversation</div>', unsafe_allow_html=True)
    chat = st.container()
    with st.form("prompt_form"):
        prompt = st.text_area("Clinician Prompt", placeholder="Summarize CT findings and suggest next steps...", height=120)
        submitted = st.form_submit_button("Send", use_container_width=True)
    if submitted and prompt.strip():
        with st.spinner("AI Assistant is reviewing the notes..."):
            response = st.session_state.pipeline.chat(prompt)
        st.session_state.history.append(("You", prompt))
        st.session_state.history.append(("MediChat", response))
    elif submitted:
        st.warning("Enter a prompt before sending.")

    with chat:
        if not st.session_state.history:
            st.info("Start the conversation by sending a prompt.")
        else:
            for sender, message in st.session_state.history:
                st.markdown(
                    f"<div class='chat-card'><span class='badge'>{sender}</span><br>{message}</div>",
                    unsafe_allow_html=True,
                )

with right:
    st.markdown('<div class="section-title">Loaded Note</div>', unsafe_allow_html=True)
    st.caption("This is the context that will be sent with your prompt.")
    st.text(f"Source: {st.session_state.note_name}")
    st.markdown(f"<div class='note-preview'>{st.session_state.note_preview}</div>", unsafe_allow_html=True)
    st.caption(
        f"Ensure `ollama serve` is running with `{OLLAMA_HOST}` or override via MEDICHAT_OLLAMA_HOST.")
