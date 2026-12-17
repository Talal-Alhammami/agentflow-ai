from pathlib import Path
from pydantic import BaseModel, Field

WORKSPACE = (
    Path(__file__).resolve().parents[2] / "workspace"
).resolve()


class FileInput(BaseModel):
    filename: str = Field(min_length=1)


def safe_path(filename: str) -> Path:
    path = (WORKSPACE / filename).resolve()

    if not path.is_relative_to(WORKSPACE):
        raise ValueError("Access outside workspace denied")

    return path


def read_file(filename: str) -> str:
    data = FileInput(filename=filename)

    path = safe_path(data.filename)

    if path.suffix.lower() not in {".txt", ".md"}:
        raise ValueError("Only TXT and MD files supported")

    if not path.is_file():
        raise FileNotFoundError("File not found")

    if path.stat().st_size > 100_000:
        raise ValueError("File exceeds 100 KB")

    return path.read_text(encoding="utf-8")