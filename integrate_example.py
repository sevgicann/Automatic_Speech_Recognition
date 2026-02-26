"""
Complete integration example: Audio → Transcription → Subtitles

This demonstrates the full workflow of converting a video to subtitles.
"""

from ai_subtitle_generator.utils import extract_audio
from ai_subtitle_generator.transcription import transcribe_audio
from ai_subtitle_generator.subtitle import create_srt_file


def generate_subtitles_from_video(
    video_path: str,
    output_srt: str = None,
    language: str = None,
    model_size: str = "base"
) -> str:
    """
    Complete pipeline: Video → Audio → Transcription → SRT Subtitles
    
    Args:
        video_path: Path to video file
        output_srt: Path to output SRT file (auto-generated if not specified)
        language: Language code (e.g., "tr" for Turkish, None for auto-detect)
        model_size: Whisper model size (tiny, base, small, medium, large)
    
    Returns:
        Path to generated SRT file
    
    Example:
        >>> srt = generate_subtitles_from_video("video.mp4", language="tr")
        >>> print(f"Subtitles saved to: {srt}")
    """
    from pathlib import Path
    
    video_path = Path(video_path)
    
    # Generate output filename if not provided
    if output_srt is None:
        output_srt = video_path.stem + ".srt"
    
    print("\n" + "="*70)
    print("SUBTITLE GENERATION PIPELINE")
    print("="*70)
    print(f"\nInput video: {video_path}")
    print(f"Output SRT: {output_srt}")
    print(f"Language: {language or 'auto-detect'}")
    print(f"Model size: {model_size}\n")
    
    # Step 1: Extract audio
    print("Step 1: Extracting audio from video...")
    print("-" * 70)
    try:
        temp_audio = f"temp_audio_{video_path.stem}.wav"
        audio_path = extract_audio(
            str(video_path),
            output_path=temp_audio,
            audio_format="wav"
        )
        print(f"✓ Audio extracted: {audio_path}\n")
    except FileNotFoundError as e:
        print(f"✗ Video file not found: {e}")
        return None
    except Exception as e:
        print(f"✗ Audio extraction failed: {e}")
        return None
    
    # Step 2: Transcribe audio
    print("Step 2: Transcribing audio using Whisper...")
    print("-" * 70)
    try:
        segments = transcribe_audio(
            audio_path,
            model_size=model_size,
            language=language
        )
        print(f"✓ Transcribed {len(segments)} segments\n")
    except FileNotFoundError as e:
        print(f"✗ Audio file not found: {e}")
        return None
    except Exception as e:
        print(f"✗ Transcription failed: {e}")
        return None
    
    # Step 3: Generate SRT file
    print("Step 3: Generating SRT subtitle file...")
    print("-" * 70)
    try:
        srt_path = create_srt_file(
            segments,
            str(output_srt),
            wrap_text_at=50
        )
        print(f"✓ SRT file created: {srt_path}\n")
    except Exception as e:
        print(f"✗ SRT generation failed: {e}")
        return None
    
    # Step 4: Cleanup
    print("Step 4: Cleaning up temporary files...")
    print("-" * 70)
    try:
        Path(temp_audio).unlink(missing_ok=True)
        print(f"✓ Temporary files removed\n")
    except Exception as e:
        print(f"⚠ Warning: Could not remove temp file: {e}\n")
    
    # Summary
    print("="*70)
    print("✓ SUBTITLE GENERATION COMPLETED SUCCESSFULLY")
    print("="*70)
    print(f"\nOutput: {srt_path}")
    print(f"Segments: {len(segments)}")
    if segments:
        print(f"Duration: {segments[-1][1]:.2f} seconds")
    
    return str(srt_path)


def main():
    """Example usage with sample data"""
    import sys
    
    if len(sys.argv) < 2:
        print("""
USAGE: python integrate_example.py <video_file> [output.srt] [language] [model_size]

EXAMPLES:
    # Basic usage (auto-detect language)
    python integrate_example.py movie.mp4
    
    # Specify output file
    python integrate_example.py movie.mp4 subtitles.srt
    
    # Turkish language
    python integrate_example.py movie.mp4 subtitles.srt tr
    
    # Custom model size
    python integrate_example.py movie.mp4 subtitles.srt en small
    
SUPPORTED LANGUAGES:
    en, tr, es, fr, de, it, pt, ru, zh, ja, ko, etc.
    
MODEL SIZES (speed vs quality):
    tiny   - Fastest (lowest quality)
    base   - Fast   (good balance) ← Default
    small  - Medium (better quality)
    medium - Slow   (very good quality)
    large  - Slowest (best quality)
        """)
        sys.exit(1)
    
    # Parse arguments
    video_path = sys.argv[1]
    output_srt = sys.argv[2] if len(sys.argv) > 2 else None
    language = sys.argv[3] if len(sys.argv) > 3 else None
    model_size = sys.argv[4] if len(sys.argv) > 4 else "base"
    
    # Run pipeline
    try:
        srt_path = generate_subtitles_from_video(
            video_path,
            output_srt=output_srt,
            language=language,
            model_size=model_size
        )
        
        if srt_path:
            print(f"\n✓ Subtitles ready: {srt_path}")
        else:
            print("\n✗ Failed to generate subtitles")
            sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n\n✗ Cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
