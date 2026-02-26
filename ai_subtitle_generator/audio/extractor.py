"""
Audio extraction from video files using FFmpeg
"""

import subprocess
import os
from pathlib import Path
from ..utils.logger import get_logger

logger = get_logger(__name__)


class AudioExtractor:
    """Extract audio from video files using FFmpeg"""
    
    SUPPORTED_FORMATS = {".mp4", ".mkv", ".avi", ".mov", ".flv", ".wmv", ".webm"}
    
    def __init__(self, ffmpeg_path: str = "ffmpeg"):
        """
        Initialize AudioExtractor
        
        Args:
            ffmpeg_path: Path to ffmpeg executable
        """
        self.ffmpeg_path = ffmpeg_path
        self._verify_ffmpeg()
    
    def _verify_ffmpeg(self) -> None:
        """Verify ffmpeg is installed and accessible"""
        try:
            subprocess.run(
                [self.ffmpeg_path, "-version"],
                capture_output=True,
                check=True
            )
            logger.info("FFmpeg is available")
        except (subprocess.CalledProcessError, FileNotFoundError):
            logger.error("FFmpeg is not installed or not in PATH")
            raise
    
    def extract(self, video_path: str, output_path: str = None, audio_format: str = "wav") -> str:
        """
        Extract audio from video file
        
        Args:
            video_path: Path to input video file
            output_path: Path to output audio file (optional)
            audio_format: Audio format (wav, mp3, aac)
            
        Returns:
            Path to extracted audio file
            
        Raises:
            ValueError: If video format is not supported
            subprocess.CalledProcessError: If extraction fails
        """
        video_path = Path(video_path)
        
        if not video_path.exists():
            raise FileNotFoundError(f"Video file not found: {video_path}")
        
        if video_path.suffix.lower() not in self.SUPPORTED_FORMATS:
            raise ValueError(
                f"Unsupported format: {video_path.suffix}. "
                f"Supported: {self.SUPPORTED_FORMATS}"
            )
        
        if output_path is None:
            output_path = video_path.stem + f".{audio_format}"
        
        logger.info(f"Extracting audio from: {video_path}")
        
        cmd = [
            self.ffmpeg_path,
            "-i", str(video_path),
            "-q:a", "0",  # Best quality
            "-map", "a",   # Extract audio only
            "-y",           # Overwrite output file
            str(output_path)
        ]
        
        try:
            subprocess.run(cmd, check=True, capture_output=True)
            logger.info(f"Audio extracted successfully: {output_path}")
            return str(output_path)
        except subprocess.CalledProcessError as e:
            logger.error(f"Audio extraction failed: {e.stderr.decode()}")
            raise
