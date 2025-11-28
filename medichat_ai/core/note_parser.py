"""Medical note loader helpers."""
from pathlib import Path
from typing import List

DEFAULT_NOTE = """Patient presents with shortness of breath. Chest CT demonstrates patchy opacities. Continue bronchodilators and monitor vitals.""".splitlines()
# DEFAULT_NOTE = """Medical Note will be loading here \n---\n---\n---\n--- """.splitlines()

class NoteParser:
    def __init__(self, data_dir: str = "notes") -> None:
        self.data_dir = Path(data_dir)

    def read_text(self, filename: str | None) -> List[str]:
        if not filename:
            return DEFAULT_NOTE
        candidate = Path(filename)
        path = candidate if candidate.exists() else self.data_dir / filename
        if not path.exists():
            return DEFAULT_NOTE
        return path.read_text(encoding="utf-8").splitlines()

    @staticmethod
    def from_bytes(blob: bytes) -> List[str]:
        text = blob.decode("utf-8", errors="ignore")
        return text.splitlines() or DEFAULT_NOTE
