"""Local GPU ASR engine abstraction (faster-whisper default, FunASR planned)."""

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Callable, List, Optional

from backend.schemas import TranscriptSegment


class BaseASREngine(ABC):
    """Abstract base class for local speech-to-text engines."""

    @abstractmethod
    def transcribe(
        self,
        audio_path: Path,
        language: str = "zh",
        keywords: Optional[List[str]] = None,
        on_progress: Optional[Callable[[float], None]] = None,
    ) -> List[TranscriptSegment]:
        """Transcribe an offline audio file into timestamped segments."""


class FasterWhisperEngine(BaseASREngine):
    """faster-whisper implementation optimized for RTX 4060 (CUDA)."""

    def transcribe(
        self,
        audio_path: Path,
        language: str = "zh",
        keywords: Optional[List[str]] = None,
        on_progress: Optional[Callable[[float], None]] = None,
    ) -> List[TranscriptSegment]:
        # TODO:
        # 1. Lazy-load WhisperModel(settings.WHISPER_MODEL, device=..., compute_type=...)
        # 2. Build concise initial_prompt from keywords
        # 3. Run model.transcribe(..., vad_filter=True) and emit progress callbacks
        raise NotImplementedError("FasterWhisperEngine.transcribe not implemented yet.")
