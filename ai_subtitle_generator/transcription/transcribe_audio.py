"""
Audio transcription utilities using faster-whisper.

This module provides clean, reusable functions for transcribing audio files
using OpenAI's Whisper model (faster-whisper implementation).
"""

from pathlib import Path
from typing import List, Tuple, Optional, Dict, Any
from faster_whisper import WhisperModel
from ..utils.logger import get_logger

logger = get_logger(__name__)


# Type aliases for cleaner signatures
Segment = Tuple[float, float, str]  # (start_time, end_time, text)
TranscriptionResult = List[Segment]


def load_whisper_model(
    model_size: str = "base",
    device: str = "auto",
    compute_type: str = "auto"
) -> WhisperModel:
    """
    Load and initialize a Whisper model.
    
    Args:
        model_size: Model size (tiny, base, small, medium, large).
                   Default: "base" (good balance of speed/accuracy).
        device: Device to use for computation (cpu, cuda, auto).
               Default: "auto" (cuda if available, else cpu).
        compute_type: Computation type for optimization.
                     Options: int8, int16, int32, float16, float32, auto.
                     Default: "auto" (best for device).
    
    Returns:
        WhisperModel: Loaded Whisper model instance.
    
    Raises:
        ValueError: If model size is invalid.
        RuntimeError: If model loading fails.
    
    Examples:
        >>> model = load_whisper_model("base")
        >>> model = load_whisper_model("small", device="cuda")
    """
    valid_sizes = {"tiny", "base", "small", "medium", "large"}
    
    if model_size not in valid_sizes:
        raise ValueError(
            f"Invalid model size: {model_size}. "
            f"Valid options: {valid_sizes}"
        )
    
    logger.info(f"Loading Whisper model: {model_size} (device: {device})")
    
    try:
        model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type,
            download_root="./models"  # Cache models locally
        )
        logger.info(f"Model loaded successfully: {model_size}")
        return model
    
    except Exception as e:
        logger.error(f"Failed to load model {model_size}: {e}")
        raise RuntimeError(f"Model loading failed: {e}") from e


def detect_language(
    audio_path: str,
    model: Optional[WhisperModel] = None,
    model_size: str = "base"
) -> Tuple[str, Dict[str, float]]:
    """
    Detect the language of an audio file using Whisper.
    
    This function analyzes the audio and returns the detected language code
    along with confidence scores for all detected languages.
    
    Args:
        audio_path: Path to audio file (wav, mp3, m4a, flac, etc.).
        model: Pre-loaded WhisperModel instance. If None, loads "base" model.
        model_size: Model size if model is not provided (default: "base").
                   Ignored if model is provided.
    
    Returns:
        Tuple[str, Dict[str, float]]: 
            - Detected language code (e.g., "tr", "en")
            - Dictionary of language probabilities (language_code -> confidence)
    
    Raises:
        FileNotFoundError: If audio file doesn't exist.
        ValueError: If audio format is not supported.
        RuntimeError: If language detection fails.
    
    Examples:
        >>> language, probs = detect_language("audio.wav")
        >>> print(f"Detected: {language}")
        Detected: tr
        
        >>> print(f"Probabilities: {probs}")
        Probabilities: {'tr': 0.95, 'en': 0.03, 'fr': 0.02}
    """
    # Validate audio file
    audio_path = Path(audio_path)
    
    if not audio_path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")
    
    supported_formats = {".wav", ".mp3", ".m4a", ".flac", ".ogg", ".opus"}
    if audio_path.suffix.lower() not in supported_formats:
        raise ValueError(
            f"Unsupported audio format: {audio_path.suffix}. "
            f"Supported: {supported_formats}"
        )
    
    # Load model if not provided
    if model is None:
        model = load_whisper_model(model_size)
    
    logger.info(f"Detecting language: {audio_path}")
    
    try:
        # Run language detection by transcribing with language=None
        # Whisper will detect the language and return it in info
        segments_iter, info = model.transcribe(
            str(audio_path),
            language=None,  # Force language detection
            task="identify_language"  # Optional: faster language identification
        )
        
        detected_language = info.language
        language_probs = info.language_probability if hasattr(info, 'language_probability') else {}
        
        logger.info(
            f"Language detected: {detected_language} "
            f"(confidence: {language_probs.get(detected_language, 'N/A'):.2%})"
        )
        
        return detected_language, language_probs
    
    except Exception as e:
        logger.error(f"Language detection failed: {e}")
        raise RuntimeError(f"Failed to detect language: {e}") from e


def transcribe_audio(
    audio_path: str,
    model: Optional[WhisperModel] = None,
    model_size: str = "base",
    language: Optional[str] = None,
    task: str = "transcribe",
    beam_size: int = 5,
    best_of: int = 5,
    temperature: float = 0.0
) -> TranscriptionResult:
    """
    Transcribe an audio file using Whisper.
    
    This function extracts speech from audio and returns segments with 
    timestamps and text. Supports auto-detection or manual language specification.
    
    Args:
        audio_path: Path to audio file (wav, mp3, m4a, flac, etc.).
        model: Pre-loaded WhisperModel instance. If None, loads "base" model.
        model_size: Model size if model is not provided (default: "base").
                   Ignored if model is provided.
        language: Language code (e.g., "en", "tr", "fr"). 
                 None for auto-detection. Turkish: "tr"
        task: Task type - "transcribe" (default) or "translate" (to English).
        beam_size: Beam size for decoding (higher = better quality, slower).
        best_of: Number of best hypotheses to keep (higher = better, slower).
        temperature: Temperature for sampling (0.0 = deterministic, 1.0 = random).
    
    Returns:
        List[Tuple[float, float, str]]: List of segments with:
            - start_time: Start time in seconds (float)
            - end_time: End time in seconds (float)
            - text: Transcribed text (str)
    
    Raises:
        FileNotFoundError: If audio file doesn't exist.
        ValueError: If audio format is not supported.
        RuntimeError: If transcription fails.
    
    Examples:
        >>> # Auto-detect language
        >>> segments = transcribe_audio("audio.wav")
        >>> for start, end, text in segments:
        ...     print(f"[{start:.2f}s - {end:.2f}s] {text}")
        
        >>> # Turkish language
        >>> segments = transcribe_audio("audio.wav", language="tr")
        
        >>> # Translation to English
        >>> segments = transcribe_audio("audio.wav", language="tr", task="translate")
    """
    # Validate audio file
    audio_path = Path(audio_path)
    
    if not audio_path.exists():
        raise FileNotFoundError(f"Audio file not found: {audio_path}")
    
    supported_formats = {".wav", ".mp3", ".m4a", ".flac", ".ogg", ".opus"}
    if audio_path.suffix.lower() not in supported_formats:
        raise ValueError(
            f"Unsupported audio format: {audio_path.suffix}. "
            f"Supported: {supported_formats}"
        )
    
    # Load model if not provided
    if model is None:
        model = load_whisper_model(model_size)
    
    # Detect language if not provided
    detected_lang = language
    lang_source = "manual"
    
    if language is None:
        logger.info("No language specified, auto-detecting...")
        try:
            detected_lang, lang_probs = detect_language(audio_path, model=model)
            lang_source = "auto-detected"
            top_prob = lang_probs.get(detected_lang, 0) if lang_probs else 0
            logger.info(
                f"✓ Language auto-detected: {detected_lang} "
                f"(confidence: {top_prob:.1%})"
            )
        except Exception as e:
            logger.warning(f"Language detection failed, continuing with auto-detect: {e}")
            detected_lang = None
    else:
        logger.info(f"Using specified language: {language}")
    
    # Log transcription info
    logger.info(
        f"Transcribing: {audio_path} "
        f"(language: {detected_lang or 'auto-detect'}, source: {lang_source}, task: {task})"
    )
    
    try:
        # Run transcription
        segments_iter, info = model.transcribe(
            str(audio_path),
            language=detected_lang,
            task=task,
            beam_size=beam_size,
            best_of=best_of,
            temperature=temperature
        )
        
        # Convert generator to list and extract segment data
        segments = []
        for segment in segments_iter:
            segments.append((
                segment.start,
                segment.end,
                segment.text.strip()
            ))
            logger.debug(
                f"[{segment.start:.2f}s - {segment.end:.2f}s] "
                f"{segment.text}"
            )
        
        # Log results with language info
        final_language = info.language or detected_lang or "unknown"
        logger.info(
            f"Transcription completed. "
            f"Segments: {len(segments)}, Final Language: {final_language}"
        )
        
        return segments
    
    except Exception as e:
        logger.error(f"Transcription failed: {e}")
        raise RuntimeError(f"Failed to transcribe audio: {e}") from e


def transcribe_batch(
    audio_paths: List[str],
    model: Optional[WhisperModel] = None,
    model_size: str = "base",
    language: Optional[str] = None,
    output_format: str = "dict"
) -> Dict[str, Any]:
    """
    Transcribe multiple audio files.
    
    Args:
        audio_paths: List of audio file paths.
        model: Pre-loaded WhisperModel for reuse.
        model_size: Model size if model not provided.
        language: Language code.
        output_format: "dict" (default) or "json" for output format.
    
    Returns:
        Dictionary mapping audio paths to transcription results.
        Failed conversions include error information.
    
    Examples:
        >>> audios = ["audio1.wav", "audio2.wav"]
        >>> results = transcribe_batch(audios, language="tr")
        >>> for audio, segments in results.items():
        ...     if "error" not in segments:
        ...         print(f"{audio}: {len(segments)} segments")
    """
    results = {}
    
    # Load model once for efficiency
    if model is None:
        model = load_whisper_model(model_size)
    
    logger.info(f"Starting batch transcription for {len(audio_paths)} files")
    
    for idx, audio_path in enumerate(audio_paths, 1):
        try:
            segments = transcribe_audio(
                audio_path,
                model=model,
                language=language
            )
            results[str(audio_path)] = segments
            logger.info(
                f"[{idx}/{len(audio_paths)}] "
                f"Successfully transcribed: {audio_path}"
            )
        
        except Exception as e:
            results[str(audio_path)] = {"error": str(e)}
            logger.warning(
                f"[{idx}/{len(audio_paths)}] "
                f"Failed to transcribe {audio_path}: {e}"
            )
    
    return results


def format_segments_as_text(
    segments: TranscriptionResult,
    include_timestamps: bool = False
) -> str:
    """
    Format transcription segments as readable text.
    
    Args:
        segments: List of (start, end, text) tuples.
        include_timestamps: Include [HH:MM:SS] timestamps.
    
    Returns:
        Formatted text string.
    
    Examples:
        >>> segments = transcribe_audio("audio.wav")
        >>> text = format_segments_as_text(segments, include_timestamps=True)
        >>> print(text)
    """
    lines = []
    
    for start, end, text in segments:
        if include_timestamps:
            hours = int(start // 3600)
            minutes = int((start % 3600) // 60)
            seconds = int(start % 60)
            timestamp = f"[{hours:02d}:{minutes:02d}:{seconds:02d}] "
            lines.append(f"{timestamp}{text}")
        else:
            lines.append(text)
    
    return "\n".join(lines)


def get_transcription_stats(segments: TranscriptionResult) -> Dict[str, Any]:
    """
    Calculate statistics about transcription segments.
    
    Args:
        segments: List of (start, end, text) tuples.
    
    Returns:
        Dictionary with statistics.
    
    Examples:
        >>> segments = transcribe_audio("audio.wav")
        >>> stats = get_transcription_stats(segments)
        >>> print(f"Total duration: {stats['total_duration']:.2f}s")
        >>> print(f"Total words: {stats['total_words']}")
    """
    if not segments:
        return {
            "total_segments": 0,
            "total_duration": 0.0,
            "total_words": 0,
            "total_characters": 0,
            "avg_segment_duration": 0.0,
            "avg_words_per_segment": 0.0
        }
    
    total_duration = segments[-1][1] if segments else 0
    total_words = sum(len(text.split()) for _, _, text in segments)
    total_chars = sum(len(text) for _, _, text in segments)
    num_segments = len(segments)
    
    return {
        "total_segments": num_segments,
        "total_duration": total_duration,
        "total_words": total_words,
        "total_characters": total_chars,
        "avg_segment_duration": total_duration / num_segments if num_segments > 0 else 0,
        "avg_words_per_segment": total_words / num_segments if num_segments > 0 else 0
    }


if __name__ == "__main__":
    # Example usage
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python transcribe_audio.py <audio_file> [language]")
        print("Examples:")
        print("  python transcribe_audio.py audio.wav")
        print("  python transcribe_audio.py audio.wav tr  # Turkish")
        sys.exit(1)
    
    audio_file = sys.argv[1]
    lang = sys.argv[2] if len(sys.argv) > 2 else None
    
    try:
        # Transcribe
        segments = transcribe_audio(audio_file, language=lang)
        
        # Display results
        print("\n" + "="*70)
        print(f"Transcription: {audio_file}")
        print("="*70 + "\n")
        
        for start, end, text in segments:
            print(f"[{start:7.2f}s - {end:7.2f}s] {text}")
        
        # Statistics
        print("\n" + "="*70)
        stats = get_transcription_stats(segments)
        print(f"Total segments: {stats['total_segments']}")
        print(f"Total duration: {stats['total_duration']:.2f}s")
        print(f"Total words: {stats['total_words']}")
        print(f"Avg words per segment: {stats['avg_words_per_segment']:.1f}")
        print("="*70)
        
    except Exception as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        sys.exit(1)
