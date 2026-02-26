"""
Transcription using OpenAI's Whisper model (faster-whisper implementation)
"""

from faster_whisper import WhisperModel
from pathlib import Path
from typing import List, Tuple
from ..utils.logger import get_logger

logger = get_logger(__name__)


class WhisperTranscriber:
    """Transcribe audio using faster-whisper"""
    
    AVAILABLE_MODELS = ["tiny", "base", "small", "medium", "large"]
    
    def __init__(self, model_size: str = "base", device: str = "auto", compute_type: str = "auto"):
        """
        Initialize WhisperTranscriber
        
        Args:
            model_size: Model size (tiny, base, small, medium, large)
            device: Device to use (cpu, cuda, auto)
            compute_type: Compute type (int8, int16, int32, float16, float32, auto)
        """
        if model_size not in self.AVAILABLE_MODELS:
            raise ValueError(
                f"Invalid model size: {model_size}. "
                f"Available: {self.AVAILABLE_MODELS}"
            )
        
        logger.info(f"Loading Whisper model: {model_size}")
        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type
        )
    
    def transcribe(
        self,
        audio_path: str,
        language: str = None,
        task: str = "transcribe"
    ) -> List[Tuple[float, float, str]]:
        """
        Transcribe audio file
        
        Args:
            audio_path: Path to audio file
            language: Language code (e.g., 'en', 'es', 'fr'). None for auto-detect
            task: Task type ('transcribe' or 'translate')
            
        Returns:
            List of tuples (start_time, end_time, text)
        """
        audio_path = Path(audio_path)
        
        if not audio_path.exists():
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        
        logger.info(f"Transcribing audio: {audio_path}")
        
        segments, info = self.model.transcribe(
            str(audio_path),
            language=language,
            task=task,
            beam_size=5,
            best_of=5
        )
        
        results = []
        for segment in segments:
            results.append((
                segment.start,
                segment.end,
                segment.text.strip()
            ))
            logger.debug(f"[{segment.start:.2f}s - {segment.end:.2f}s] {segment.text}")
        
        logger.info(f"Transcription completed. Segments: {len(results)}")
        return results
