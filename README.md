# MediChat AI – Talk to Clinical Notes

> **Talk to Clinical Notes**:
- MediChat AI enables natural language conversations with clinical notes using large language models (LLMs) running locally.
- This AI agent leverages advanced LLM technology to interpret and generate clinical documentation, helping clinicians interact with their medical data efficiently while maintaining data privacy.

> MODEL: **Llama 3.1**

## 🖼 Visual Gallery
<div align="center">
  <img src="test_images/MediChat --- App.png" alt="Streamlit layout" style="width: 90%; max-width: 900px;" />
  <p><sub>Drag-or-upload panel with dark pastel styling.</sub></p>

  <img src="test_images/MediChat --- Example.png" alt="Conversation example" style="width: 90%; max-width: 900px; margin-top: 1.5rem;" />
  <p><sub>Conversation history paired with loaded note context.</sub></p>
</div>

*(Screenshots sourced from the `test_images/` folder – feel free to swap in your own anonymized notes.)*

> **Data note:** the clinical note shown in the screenshots comes from `test_data/test_patient_1.txt` and is fully simulated for demonstration purposes.

## ✨ Why MediChat?
- **Trust your data** – everything runs against the Ollama instance you control (`MEDICHAT_OLLAMA_HOST` defaults to `http://localhost:11434`).
- **Drag-or-upload notes** – drop TXT/CSV/JSON directly into the UI or point the pipeline at disk files.
- **Real-time context** – every chat prompt carries the loaded clinical note to Llama 3.1 for grounded answers.
- **Modular pipeline** – the `MediChatPipeline` can power Streamlit, notebooks, or backend workflows.

## 🧭 Project Layout
```
medichat-ai/
├── app.py                  # Streamlit UI
├── medichat_ai/
│   ├── __init__.py
│   ├── core/
│   │   ├── llm_client.py   # Llama 3.1 (Ollama) chat client
│   │   └── note_parser.py  # File + byte ingestion helpers
│   └── pipeline/
│       └── client.py       # MediChatPipeline orchestrator
├── test_data/              # Sample de-identified notes
├── test_images/            # UI screenshots used above
├── requirements.txt
└── setup.py
```

## 🚀 Quickstart (Streamlit UI)
```bash
cd medichat-ai
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## 🧱 Pipeline Usage
```python
from medichat_ai import MediChatPipeline

pipe = MediChatPipeline(notes_path="test_data/test_patient_1.txt")
print(pipe.chat("Summarize respiratory findings and provide next steps."))
```

## 🔌 Ollama Setup
```bash
ollama pull llama3.1
ollama serve
```
Override the host with `export MEDICHAT_OLLAMA_HOST="http://host:port"` when your Ollama instance lives elsewhere.

## 🛠 Tech Stack
- **Streamlit** – responsive dark UI + drag/upload widgets.
- **Python requests / ollama** – lightweight client for local LLM calls.
- **python-dotenv** – simple environment configuration.
- **Ollama Llama 3.1** – purely local reasoning for PHI-safe workflows.

## 🤝 Contributing
1. Fork this repo and create a feature branch.
2. Add or replace screenshots in `test_images/` to reflect your changes.
3. Submit a PR with context + before/after visuals.

## 📜 License
MIT – use it freely in clinical prototypes, but remember to respect PHI/PII policies when loading real notes.
