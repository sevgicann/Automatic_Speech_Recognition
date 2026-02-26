"""
SRT subtitle file generation and formatting
"""

from pathlib import Path
from typing import List, Tuple
from ..utils.logger import get_logger

logger = get_logger(__name__)


class SubtitleGenerator:
    """Generate SRT subtitle files"""
    
    def __init__(self, chars_per_line: int = 42):
        """
        Initialize SubtitleGenerator
        
        Args:
            chars_per_line: Maximum characters per line in subtitle
        """
        self.chars_per_line = chars_per_line
    
    @staticmethod
    def _time_to_srt_format(seconds: float) -> str:
        """
        Convert seconds to SRT time format (HH:MM:SS,mmm)
        
        Args:
            seconds: Time in seconds
            
        Returns:
            Time in SRT format
        """
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"
    
    def _wrap_text(self, text: str) -> str:
        """
        Wrap text to fit within chars_per_line
        
        Args:
            text: Text to wrap
            
        Returns:
            Wrapped text
        """
        words = text.split()
        lines = []
        current_line = []
        
        for word in words:
            current_line.append(word)
            if len(" ".join(current_line)) > self.chars_per_line:
                current_line.pop()
                if current_line:
                    lines.append(" ".join(current_line))
                current_line = [word]
        
        if current_line:
            lines.append(" ".join(current_line))
        
        return "\n".join(lines)
    
    def generate(
        self,
        segments: List[Tuple[float, float, str]],
        output_path: str
    ) -> str:
        """
        Generate SRT subtitle file
        
        Args:
            segments: List of tuples (start_time, end_time, text)
            output_path: Path to output SRT file
            
        Returns:
            Path to generated subtitle file
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"Generating subtitle file: {output_path}")
        
        with open(output_path, "w", encoding="utf-8") as f:
            for idx, (start, end, text) in enumerate(segments, 1):
                # Subtitle number
                f.write(f"{idx}\n")
                
                # Time range
                start_time = self._time_to_srt_format(start)
                end_time = self._time_to_srt_format(end)
                f.write(f"{start_time} --> {end_time}\n")
                
                # Text (wrapped)
                wrapped_text = self._wrap_text(text)
                f.write(f"{wrapped_text}\n\n")
        
        logger.info(f"Subtitle file created: {output_path}")
        return str(output_path)
