"""
AI Subtitle Generator - Main Entry Point

Complete pipeline for converting video files to subtitle files:
1. Extract audio from video using FFmpeg
2. Transcribe audio using Whisper
3. Generate SRT subtitle file

Usage:
    python -m ai_subtitle_generator.main <video_file> [--output OUTPUT.srt] [--language LANG]
"""

import sys
import argparse
from pathlib import Path
from typing import Optional
import time

from .utils.logger import get_logger
from .utils import extract_audio
from .transcription import transcribe_audio, load_whisper_model
from .subtitle import create_srt_file

logger = get_logger(__name__)


class SubtitleGenerator:
    """Main pipeline for video-to-subtitle generation"""
    
    SUPPORTED_VIDEO_FORMATS = {".mp4", ".mkv", ".avi", ".mov", ".flv", ".wmv", ".webm", ".m4v", ".3gp"}
    SUPPORTED_LANGUAGES = {
        "auto": "Auto-detect",
        "en": "English",
        "tr": "Turkish",
        "es": "Spanish",
        "fr": "French",
        "de": "German",
        "it": "Italian",
        "pt": "Portuguese",
        "ru": "Russian",
        "zh": "Chinese Simplified",
        "ja": "Japanese",
        "ko": "Korean",
        "ar": "Arabic",
        "hi": "Hindi",
    }
    
    def __init__(self, verbose: bool = False):
        """
        Initialize SubtitleGenerator
        
        Args:
            verbose: Enable verbose logging
        """
        self.verbose = verbose
        self.temp_files = []
    
    def validate_video(self, video_path: str) -> bool:
        """
        Validate video file exists and has supported format
        
        Args:
            video_path: Path to video file
            
        Returns:
            bool: True if valid
            
        Raises:
            FileNotFoundError: If video doesn't exist
            ValueError: If format not supported
        """
        video_path = Path(video_path)
        
        if not video_path.exists():
            raise FileNotFoundError(f"Video file not found: {video_path}")
        
        if video_path.suffix.lower() not in self.SUPPORTED_VIDEO_FORMATS:
            raise ValueError(
                f"Unsupported video format: {video_path.suffix}\n"
                f"Supported formats: {', '.join(self.SUPPORTED_VIDEO_FORMATS)}"
            )
        
        return True
    
    def cleanup_temp_files(self) -> None:
        """Remove temporary files created during processing"""
        if not self.temp_files:
            return
        
        logger.debug("Cleaning up temporary files...")
        
        for temp_file in self.temp_files:
            try:
                Path(temp_file).unlink(missing_ok=True)
                logger.debug(f"Removed: {temp_file}")
            except Exception as e:
                logger.warning(f"Could not remove temp file {temp_file}: {e}")
    
    def process(
        self,
        video_path: str,
        output_srt: Optional[str] = None,
        language: Optional[str] = None,
        model_size: str = "base"
    ) -> str:
        """
        Main pipeline: Video → Audio → Transcription → SRT
        
        Args:
            video_path: Path to input video file
            output_srt: Path to output SRT file (auto-generated if None)
            language: Language code (None = auto-detect)
            model_size: Whisper model size (tiny, base, small, medium, large)
            
        Returns:
            str: Path to generated SRT file
            
        Raises:
            FileNotFoundError: If video not found
            ValueError: If invalid format
            RuntimeError: If processing fails
        """
        start_time = time.time()
        video_path = Path(video_path)
        
        logger.info("=" * 70)
        logger.info("SUBTITLE GENERATION PIPELINE")
        logger.info("=" * 70)
        
        try:
            # Validate input
            logger.info(f"\n[1/4] Validating video file...")
            self.validate_video(str(video_path))
            logger.info(f"[DONE] Video file valid: {video_path}")
            
            # Generate output path if not provided
            if output_srt is None:
                output_srt = video_path.stem + ".srt"
            output_srt = Path(output_srt)
            logger.info(f"[DONE] Output file: {output_srt}")
            
            # Display configuration
            lang_display = self.SUPPORTED_LANGUAGES.get(language, language or "auto-detect")
            logger.info(f"[DONE] Language: {lang_display}")
            logger.info(f"[DONE] Model size: {model_size}")
            
            # Step 1: Extract audio
            logger.info(f"\n[2/4] Extracting audio from video...")
            audio_path = self._step_extract_audio(video_path)
            
            # Step 2: Transcribe audio
            logger.info(f"\n[3/4] Transcribing audio...")
            segments = self._step_transcribe_audio(audio_path, language, model_size)
            
            # Step 3: Generate SRT
            logger.info(f"\n[4/4] Generating SRT subtitle file...")
            srt_path = self._step_generate_srt(segments, output_srt)
            
            # Cleanup
            logger.info(f"\nCleaning up temporary files...")
            self.cleanup_temp_files()
            
            # Summary
            elapsed = time.time() - start_time
            logger.info("\n" + "=" * 70)
            logger.info("[DONE] SUBTITLE GENERATION COMPLETED SUCCESSFULLY")
            logger.info("=" * 70)
            logger.info(f"\nOutput file: {srt_path}")
            logger.info(f"Segments: {len(segments)}")
            if segments:
                total_duration = segments[-1][1]
                logger.info(f"Duration: {total_duration:.2f} seconds ({int(total_duration//60)}:{int(total_duration%60):02d})")
            logger.info(f"Time elapsed: {elapsed:.2f} seconds\n")
            
            return str(srt_path.resolve())
        
        except KeyboardInterrupt:
            logger.error("\n[CANCELLED] Process cancelled by user")
            self.cleanup_temp_files()
            raise
        except Exception as e:
            logger.error(f"\n[ERROR] Process failed: {e}")
            self.cleanup_temp_files()
            raise
    
    def _step_extract_audio(self, video_path: Path) -> str:
        """Extract audio from video file"""
        try:
            temp_audio = f".tmp_audio_{video_path.stem}_{int(time.time())}.wav"
            self.temp_files.append(temp_audio)
            
            audio_path = extract_audio(
                str(video_path),
                output_path=temp_audio,
                audio_format="wav"
            )
            
            file_size = Path(audio_path).stat().st_size / (1024*1024)
            logger.info(f"[DONE] Audio extracted: {Path(audio_path).name} ({file_size:.2f} MB)")
            
            return audio_path
        
        except Exception as e:
            logger.error(f"[ERROR] Audio extraction failed: {e}")
            raise RuntimeError(f"Failed to extract audio: {e}") from e
    
    def _step_transcribe_audio(
        self,
        audio_path: str,
        language: Optional[str],
        model_size: str
    ) -> list:
        """Transcribe audio using Whisper"""
        try:
            # Pre-load model for better performance tracking
            logger.info(f"Loading Whisper model ({model_size})...")
            model = load_whisper_model(model_size)
            logger.info(f"[DONE] Model loaded")
            
            # Transcribe
            logger.info(f"Transcribing audio...")
            segments = transcribe_audio(
                audio_path,
                model=model,
                language=language,
                beam_size=5,
                best_of=5
            )
            
            logger.info(f"[DONE] Transcription complete: {len(segments)} segments")
            
            return segments
        
        except Exception as e:
            logger.error(f"[ERROR] Transcription failed: {e}")
            raise RuntimeError(f"Failed to transcribe audio: {e}") from e
    
    def _step_generate_srt(self, segments: list, output_path: Path) -> str:
        """Generate SRT subtitle file"""
        try:
            srt_path = create_srt_file(
                segments,
                str(output_path),
                wrap_text_at=50
            )
            
            file_size = Path(srt_path).stat().st_size / 1024
            logger.info(f"[DONE] SRT file created: {Path(srt_path).name} ({file_size:.2f} KB)")
            
            return srt_path
        
        except Exception as e:
            logger.error(f"[ERROR] SRT generation failed: {e}")
            raise RuntimeError(f"Failed to generate SRT: {e}") from e


def create_parser() -> argparse.ArgumentParser:
    """Create command-line argument parser"""
    parser = argparse.ArgumentParser(
        prog="ai_subtitle_generator",
        description="Convert video files to subtitle files using AI",
        epilog="""
Examples:
  # Basic usage (auto-detect language)
  python -m ai_subtitle_generator.main video.mp4
  
  # Specify output file and language
  python -m ai_subtitle_generator.main video.mp4 --language tr --output subs.srt
  
  # Use smaller model for faster processing
  python -m ai_subtitle_generator.main video.mp4 --model tiny
  
  # Verbose output
  python -m ai_subtitle_generator.main video.mp4 --verbose
        """,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    # Positional arguments
    parser.add_argument(
        "video",
        help="Path to input video file"
    )
    
    # Optional arguments
    parser.add_argument(
        "-o", "--output",
        help="Path to output SRT file (default: <video_name>.srt)",
        default=None,
        metavar="FILE"
    )
    
    parser.add_argument(
        "-l", "--language",
        help="Language code (default: auto-detect). Examples: en, tr, es, fr, de, zh, ja, ko",
        default=None,
        metavar="LANG"
    )
    
    parser.add_argument(
        "-m", "--model",
        help="Whisper model size (default: base)",
        choices=["tiny", "base", "small", "medium", "large"],
        default="base",
        metavar="SIZE"
    )
    
    parser.add_argument(
        "-v", "--verbose",
        help="Enable verbose logging",
        action="store_true"
    )
    
    parser.add_argument(
        "--version",
        help="Show version information",
        action="store_true"
    )
    
    return parser


def main(argv: Optional[list] = None) -> int:
    """
    Main entry point
    
    Args:
        argv: Command-line arguments (sys.argv[1:] if None)
        
    Returns:
        int: Exit code (0 for success, 1 for error)
    """
    try:
        # Parse arguments
        parser = create_parser()
        args = parser.parse_args(argv)
        
        # Handle version flag
        if args.version:
            from . import __version__
            print(f"AI Subtitle Generator v{__version__}")
            return 0
        
        # Create generator
        generator = SubtitleGenerator(verbose=args.verbose)
        
        # Process video
        srt_path = generator.process(
            video_path=args.video,
            output_srt=args.output,
            language=args.language,
            model_size=args.model
        )
        
        print(f"\n[SUCCESS] Subtitles saved to: {srt_path}")
        return 0
    
    except FileNotFoundError as e:
        logger.error(f"\n[ERROR] File error: {e}")
        return 1
    except ValueError as e:
        logger.error(f"\n[ERROR] Invalid input: {e}")
        return 1
    except RuntimeError as e:
        logger.error(f"\n[ERROR] Runtime error: {e}")
        return 1
    except KeyboardInterrupt:
        logger.error("\n[CANCELLED] User cancelled operation")
        return 130
    except Exception as e:
        logger.error(f"\n[ERROR] Unexpected error: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
