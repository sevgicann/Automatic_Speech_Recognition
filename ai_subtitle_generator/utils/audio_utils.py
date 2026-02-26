"""
Audio extraction utilities using FFmpeg
"""

import subprocess
import os
from pathlib import Path
from typing import Optional
from .logger import get_logger

logger = get_logger(__name__)


def extract_audio(
    video_path: str,
    output_path: Optional[str] = None,
    audio_format: str = "wav",
    ffmpeg_path: str = "ffmpeg"
) -> str:
    """
    Extract audio from a video file using FFmpeg.
    
    This function extracts the audio stream from a video file and saves it
    as an audio file. It handles errors gracefully and validates inputs.
    
    Args:
        video_path: Path to the input video file.
        output_path: Path to save the extracted audio file. If None, uses
                    the video filename with the audio format extension.
        audio_format: Audio format (default: "wav"). Options: wav, mp3, aac, flac, m4a.
        ffmpeg_path: Path to ffmpeg executable (default: "ffmpeg"). 
                    Use full path if not in system PATH.
    
    Returns:
        str: Absolute path to the extracted audio file.
    
    Raises:
        FileNotFoundError: If video file doesn't exist or ffmpeg is not found.
        ValueError: If video format is not supported.
        subprocess.CalledProcessError: If ffmpeg extraction fails.
        
    Examples:
        >>> # Basic usage
        >>> audio = extract_audio("movie.mp4")
        >>> print(audio)
        '/path/to/movie.wav'
        
        >>> # Specify output path and format
        >>> audio = extract_audio("movie.mp4", "output.mp3", audio_format="mp3")
        
        >>> # Custom ffmpeg path
        >>> audio = extract_audio("movie.mp4", ffmpeg_path="/usr/bin/ffmpeg")
    """
    # Validate and normalize video path
    video_path = Path(video_path)
    
    if not video_path.exists():
        raise FileNotFoundError(f"Video file not found: {video_path}")
    
    # Supported video formats
    supported_formats = {".mp4", ".mkv", ".avi", ".mov", ".flv", ".wmv", ".webm", ".m4v", ".3gp"}
    if video_path.suffix.lower() not in supported_formats:
        raise ValueError(
            f"Unsupported video format: {video_path.suffix}. "
            f"Supported formats: {', '.join(supported_formats)}"
        )
    
    # Determine output path if not provided
    if output_path is None:
        output_path = video_path.with_suffix(f".{audio_format}")
    
    output_path = Path(output_path)
    
    # Create output directory if it doesn't exist
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    logger.info(f"Extracting audio from: {video_path}")
    logger.info(f"Output format: {audio_format}")
    
    # Build ffmpeg command
    cmd = [
        ffmpeg_path,
        "-i", str(video_path),      # Input file
        "-q:a", "0",                 # Best quality audio
        "-map", "a",                 # Extract audio only
        "-y",                        # Overwrite output file
        str(output_path)             # Output file
    ]
    
    try:
        # Run ffmpeg command
        result = subprocess.run(
            cmd,
            check=True,
            capture_output=True,
            text=True,
            timeout=3600  # 1 hour timeout
        )
        
        # Verify output file was created
        if not output_path.exists():
            raise FileNotFoundError(f"Failed to create output file: {output_path}")
        
        file_size = output_path.stat().st_size
        logger.info(
            f"Audio extracted successfully: {output_path} "
            f"({file_size / (1024*1024):.2f} MB)"
        )
        
        return str(output_path.resolve())
    
    except subprocess.TimeoutExpired:
        logger.error("Audio extraction timeout (exceeded 1 hour)")
        output_path.unlink(missing_ok=True)
        raise TimeoutError("Video processing exceeded 1 hour timeout")
    
    except subprocess.CalledProcessError as e:
        logger.error(f"FFmpeg error: {e.stderr}")
        output_path.unlink(missing_ok=True)
        raise RuntimeError(
            f"Failed to extract audio from video. "
            f"FFmpeg error: {e.stderr[:200]}"
        ) from e
    
    except FileNotFoundError as e:
        logger.error(f"FFmpeg not found at: {ffmpeg_path}")
        raise FileNotFoundError(
            f"FFmpeg executable not found at '{ffmpeg_path}'. "
            f"Ensure FFmpeg is installed and in system PATH.\n"
            f"Download from: https://ffmpeg.org/download.html"
        ) from e


def extract_audio_batch(
    video_paths: list,
    output_dir: str = ".",
    audio_format: str = "wav",
    ffmpeg_path: str = "ffmpeg"
) -> dict:
    """
    Extract audio from multiple video files.
    
    Args:
        video_paths: List of video file paths.
        output_dir: Directory to save extracted audio files.
        audio_format: Audio format (default: "wav").
        ffmpeg_path: Path to ffmpeg executable.
    
    Returns:
        dict: Mapping of video paths to extracted audio paths.
              Failed conversions are included with error messages.
    
    Examples:
        >>> videos = ["movie1.mp4", "movie2.mp4"]
        >>> results = extract_audio_batch(videos)
        >>> for video, audio in results.items():
        ...     print(f"{video} -> {audio}")
    """
    results = {}
    
    logger.info(f"Starting batch audio extraction for {len(video_paths)} files")
    
    for idx, video_path in enumerate(video_paths, 1):
        try:
            # Generate output filename
            video_name = Path(video_path).stem
            output_file = f"{output_dir}/{video_name}.{audio_format}"
            
            # Extract audio
            audio_path = extract_audio(
                video_path,
                output_path=output_file,
                audio_format=audio_format,
                ffmpeg_path=ffmpeg_path
            )
            
            results[str(video_path)] = audio_path
            logger.info(f"[{idx}/{len(video_paths)}] Successfully extracted: {video_path}")
        
        except Exception as e:
            results[str(video_path)] = {"error": str(e)}
            logger.warning(f"[{idx}/{len(video_paths)}] Failed to extract {video_path}: {e}")
    
    return results


if __name__ == "__main__":
    # Example usage
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python audio_utils.py <video_file> [output_path] [format]")
        print("Example: python audio_utils.py movie.mp4 output.wav wav")
        sys.exit(1)
    
    video = sys.argv[1]
    output = sys.argv[2] if len(sys.argv) > 2 else None
    fmt = sys.argv[3] if len(sys.argv) > 3 else "wav"
    
    try:
        audio_file = extract_audio(video, output, fmt)
        print(f"✓ Audio extracted: {audio_file}")
    except Exception as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        sys.exit(1)
