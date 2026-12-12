"""Measure from the committed user-turn boundary to the first bot speech."""

from pipecat.frames.frames import (
    BotStartedSpeakingFrame,
    InterruptionFrame,
    UserStartedSpeakingFrame,
    UserStoppedSpeakingFrame,
)
from pipecat.observers.base_observer import BaseObserver, FramePushed
from pipecat.processors.frame_processor import FrameDirection

from .transcript import TranscriptLogger


class TurnLatencyObserver(BaseObserver):
    def __init__(self, transcript: TranscriptLogger):
        super().__init__(observe_every_push=False)
        self._transcript = transcript
        self._user_stopped_ns: int | None = None

    async def on_push_frame(self, data: FramePushed) -> None:
        if not data.first_push or data.direction != FrameDirection.DOWNSTREAM:
            return

        frame = data.frame
        if isinstance(frame, (UserStartedSpeakingFrame, InterruptionFrame)):
            self._user_stopped_ns = None
        elif isinstance(frame, UserStoppedSpeakingFrame):
            self._user_stopped_ns = data.timestamp
        elif isinstance(frame, BotStartedSpeakingFrame):
            started_ns = self._user_stopped_ns
            if started_ns is not None and data.timestamp >= started_ns:
                self._user_stopped_ns = None
                self._transcript.write_latency(started_ns, data.timestamp)
