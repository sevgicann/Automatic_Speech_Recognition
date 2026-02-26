"""Transcription module using Faster-Whisper"""

from .whisper_transcriber import WhisperTranscriber
from .transcribe_audio import (
    load_whisper_model,
    detect_language,
    transcribe_audio,
    transcribe_batch,
    format_segments_as_text,
    get_transcription_stats
)

__all__ = [
    "WhisperTranscriber",
    "load_whisper_model",
    "detect_language",
    "transcribe_audio",
    "transcribe_batch",
    "format_segments_as_text",
    "get_transcription_stats"
]
