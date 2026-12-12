from __future__ import annotations

import re

import pytest

from voice_agent.cli import has_video_link
from voice_agent.transcript import TranscriptLogger, read_transcript

from .conftest import ROOT

SECRET_PATTERNS = [
    re.compile(r"sk-(?!replace_me)[A-Za-z0-9_-]{20,}"),  # OpenAI / Anthropic
    re.compile(r"\b[0-9a-f]{40}\b"),  # Deepgram
]


def test_env_example_has_no_real_key():
    content = (ROOT / ".env.example").read_text(encoding="utf-8")
    assert "OPENAI_API_KEY=sk-replace_me" in content
    for pattern in SECRET_PATTERNS:
        assert not pattern.search(content)


def test_gitignore_protects_secrets_and_logs():
    ignored = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert ".env" in ignored
    assert "logs/*" in ignored


def test_no_secret_in_tracked_sources():
    for path in [*ROOT.glob("src/**/*.py"), *ROOT.glob("*.md"), *ROOT.glob("docs/**/*.md")]:
        text = path.read_text(encoding="utf-8")
        for pattern in SECRET_PATTERNS:
            assert not pattern.search(text), f"Có thể lộ secret trong {path}"


@pytest.mark.parametrize(
    "text",
    [
        "Video: https://drive.google.com/file/d/1AbC_dEf-123/view?usp=sharing",
        "[demo](https://drive.google.com/open?id=1AbC_dEf-123)",
    ],
)
def test_video_link_accepts_drive_file(text):
    assert has_video_link(text)


@pytest.mark.parametrize(
    "text",
    [
        "",
        "Link video: <dán link Google Drive vào đây>",
        "https://drive.google.com/file/d/<id>/view",
        "https://youtu.be/1AbC_dEf-123",
    ],
)
def test_video_link_rejects_missing_or_non_drive(text):
    assert not has_video_link(text)


def test_report_template_has_no_video_link_yet():
    """Mẫu phát cho học viên không được pass sẵn mục video của submission-check."""
    assert not has_video_link((ROOT / "report" / "README.md").read_text(encoding="utf-8"))


def test_transcript_logger_writes_jsonl(tmp_path):
    log = TranscriptLogger("abc123", log_dir=tmp_path)
    log.write("user", "xin chào")
    log.write("assistant", "")  # bỏ qua câu rỗng
    log.write("assistant", "chào bạn", interrupted=False)
    rows = read_transcript(log.path)
    assert [r["role"] for r in rows] == ["user", "assistant"]
    assert rows[0]["text"] == "xin chào" and rows[1]["interrupted"] is False
