from __future__ import annotations

import pytest
from pipecat.frames.frames import (
    BotStartedSpeakingFrame,
    InterruptionFrame,
    UserStartedSpeakingFrame,
    UserStoppedSpeakingFrame,
)
from pipecat.observers.base_observer import FramePushed
from pipecat.processors.frame_processor import FrameDirection, FrameProcessor

from voice_agent.cli import build_parser
from voice_agent.transcript import TranscriptLogger, read_transcript


@pytest.mark.asyncio
async def test_latency_counts_first_response_after_an_uncancelled_turn(tmp_path):
    from voice_agent.latency_observer import TurnLatencyObserver

    transcript = TranscriptLogger("test", tmp_path)
    observer = TurnLatencyObserver(transcript)
    processor = FrameProcessor()

    async def emit(frame, ms, direction=FrameDirection.DOWNSTREAM, first_push=True):
        await observer.on_push_frame(
            FramePushed(
                processor, processor, frame, direction, ms * 1_000_000, first_push=first_push,
            )
        )

    await emit(BotStartedSpeakingFrame(), 10)  # Greeting.
    await emit(UserStoppedSpeakingFrame(), 100)
    await emit(InterruptionFrame(), 110)
    await emit(BotStartedSpeakingFrame(), 130)
    await emit(UserStoppedSpeakingFrame(), 200)
    await emit(UserStartedSpeakingFrame(), 210)  # User resumes before any answer.
    await emit(BotStartedSpeakingFrame(), 230)
    stopped = UserStoppedSpeakingFrame()
    await emit(stopped, 300)
    await emit(stopped, 330, first_push=False)
    await emit(BotStartedSpeakingFrame(), 350, FrameDirection.UPSTREAM)
    await emit(BotStartedSpeakingFrame(), 750)
    await emit(BotStartedSpeakingFrame(), 800)  # Another chunk of the same answer.

    rows = read_transcript(transcript.path)
    assert len(rows) == 1
    assert rows[0]["session"] == "test"
    assert rows[0]["event"] == "latency"
    assert rows[0]["user_stopped_ns"] == 300_000_000
    assert rows[0]["bot_started_ns"] == 750_000_000
    assert rows[0]["latency_ms"] == 450.0


def test_latency_cli_reads_multiple_files_globs_and_skips_legacy_rows(tmp_path, capsys):
    old = TranscriptLogger("old", tmp_path)
    old.write("user", "Legacy transcript")
    first = TranscriptLogger("one", tmp_path)
    for duration in range(100, 1000, 100):
        first.write_latency(0, duration * 1_000_000)
    second = TranscriptLogger("two", tmp_path)
    second.write_latency(0, 1_000_000_000)

    args = build_parser().parse_args(
        ["latency", str(tmp_path / "transcript-*.jsonl"), str(second.path)]
    )
    assert args.func(args) == 0
    output = capsys.readouterr().out
    assert "10 lượt" in output
    assert "550.00 ms" in output
    assert "900.00 ms" in output


def test_latency_cli_explains_when_the_transcript_has_no_measurements(tmp_path, capsys):
    transcript = TranscriptLogger("old", tmp_path)
    transcript.write("assistant", "Legacy transcript")
    args = build_parser().parse_args(["latency", str(transcript.path)])
    assert args.func(args) == 1
    assert "Chưa có số đo latency" in capsys.readouterr().out
