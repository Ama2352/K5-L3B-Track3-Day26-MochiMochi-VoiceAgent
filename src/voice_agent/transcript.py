"""Ghi transcript hội thoại ra JSONL — dùng để đánh giá (docs/EVALUATION.md)."""

from __future__ import annotations

import json
import time
from pathlib import Path

from .config import PROJECT_ROOT

LOG_DIR = PROJECT_ROOT / "logs"


class TranscriptLogger:
    """Mỗi dòng: {"ts", "session", "role", "text", ...extra}. Không ghi audio, không ghi key."""

    def __init__(self, session_id: str, log_dir: Path = LOG_DIR):
        self.session_id = session_id
        log_dir.mkdir(parents=True, exist_ok=True)
        self.path = log_dir / f"transcript-{session_id}.jsonl"

    def write(self, role: str, text: str | None, **extra: object) -> None:
        if not text:
            return
        record = {
            "role": role,
            "text": text,
            **extra,
        }
        self._append(record)

    def write_latency(self, user_stopped_ns: int, bot_started_ns: int) -> None:
        self._append(
            {
                "role": "event",
                "text": "",
                "event": "latency",
                "user_stopped_ns": user_stopped_ns,
                "bot_started_ns": bot_started_ns,
                "latency_ms": (bot_started_ns - user_stopped_ns) / 1_000_000,
            }
        )

    def _append(self, record: dict[str, object]) -> None:
        row = {"ts": round(time.time(), 3), "session": self.session_id, **record}
        with self.path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")


def read_transcript(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]
