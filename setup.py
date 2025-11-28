from setuptools import setup, find_packages

setup(
    name="medichat-ai",
    version="0.1.0",
    description="Streamlit assistant for chatting with medical notes via Ollama Llama 3.1",
    packages=find_packages(),
    install_requires=[
        "python-dotenv>=1.0.1",
        "requests>=2.31.0",
        "streamlit>=1.40.0",
    ],
)
