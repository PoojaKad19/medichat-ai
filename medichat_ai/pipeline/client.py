"""High-level pipeline to chat with medical notes."""
from typing import List, Optional
from ..core.note_parser import NoteParser
from ..core.llm_client import LLMClient


class MediChatPipeline:
    def __init__(self, notes_path: Optional[str] = None) -> None:
        self.parser = NoteParser()
        self.llm = LLMClient()
        self.context = self.parser.read_text(notes_path)

    def load_notes(self, filename: str) -> None:
        self.context = self.parser.read_text(filename)

    def load_bytes(self, data: bytes) -> None:
        self.context = self.parser.from_bytes(data)

    def chat(self, prompt: str, extra_context: Optional[List[str]] = None) -> str:
        context = self.context
        if extra_context:
            context = context + extra_context
        return self.llm.generate(prompt, context)
