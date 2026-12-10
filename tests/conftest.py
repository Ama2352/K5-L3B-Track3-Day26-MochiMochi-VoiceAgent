from __future__ import annotations

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def base_env(tmp_path: Path) -> dict[str, str]:
    """Env tối thiểu hợp lệ, độc lập với file .env của máy đang chạy test."""
    kb = tmp_path / "kb.md"
    kb.write_text("## Câu hỏi?\nCâu trả lời.\n", encoding="utf-8")
    return {
        "OPENAI_API_KEY": "sk-test-not-a-real-key",
        "KNOWLEDGE_PATH": str(kb),
    }
