#!/usr/bin/env python3
"""
Quick demo and test script for AI Subtitle Generator

This script demonstrates how to use the CLI and provides a test workflow.
"""

import sys
import subprocess
from pathlib import Path


def print_header(title: str):
    """Print formatted header"""
    print("\n" + "="*70)
    print(f"► {title}")
    print("="*70 + "\n")


def test_cli_help():
    """Test: Show CLI help"""
    print_header("Testing: CLI Help")
    
    cmd = [sys.executable, "-m", "ai_subtitle_generator.main", "--help"]
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        print("✓ CLI help works!")
        print("\nHelp output:")
        print("-" * 70)
        print(result.stdout[:500])
        if len(result.stdout) > 500:
            print("... [truncated]")
        print("-" * 70)
    else:
        print("✗ CLI help failed!")
        print(result.stderr)


def test_version():
    """Test: Show version"""
    print_header("Testing: Version Information")
    
    cmd = [sys.executable, "-m", "ai_subtitle_generator.main", "--version"]
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if result.returncode == 0:
        print(f"✓ Version: {result.stdout.strip()}")
    else:
        print("✗ Version check failed")


def test_imports():
    """Test: Module imports"""
    print_header("Testing: Module Imports")
    
    try:
        from ai_subtitle_generator.main import SubtitleGenerator
        print("✓ SubtitleGenerator imported")
        
        from ai_subtitle_generator.utils import extract_audio
        print("✓ extract_audio imported")
        
        from ai_subtitle_generator.transcription import transcribe_audio
        print("✓ transcribe_audio imported")
        
        from ai_subtitle_generator.subtitle import create_srt_file
        print("✓ create_srt_file imported")
        
        print("\n✓ All imports successful!")
        return True
    
    except ImportError as e:
        print(f"✗ Import failed: {e}")
        return False


def test_sample_srt_generation():
    """Test: Generate sample SRT without video"""
    print_header("Testing: Sample SRT Generation")
    
    try:
        from ai_subtitle_generator.subtitle import create_srt_file
        
        # Sample segments
        segments = [
            (0.0, 2.5, "Welcome to the subtitle generator"),
            (2.5, 5.0, "This is a test of the generator"),
            (5.0, 8.5, "SRT files are standard subtitle format"),
            (8.5, 11.0, "They work with any video player"),
            (11.0, 13.5, "Generation is complete!"),
        ]
        
        # Create SRT
        output = "test_sample.srt"
        srt_path = create_srt_file(segments, output)
        
        # Read and display
        with open(srt_path, 'r') as f:
            content = f.read()
        
        print(f"✓ Sample SRT created: {srt_path}\n")
        print("Content preview:")
        print("-" * 70)
        print(content[:400])
        if len(content) > 400:
            print("... [truncated]")
        print("-" * 70)
        
        # Cleanup
        Path(output).unlink(missing_ok=True)
        
    except Exception as e:
        print(f"✗ SRT generation failed: {e}")


def show_cli_examples():
    """Show CLI usage examples"""
    print_header("CLI Usage Examples")
    
    examples = [
        ("Basic usage", "python -m ai_subtitle_generator.main video.mp4"),
        ("Turkish language", "python -m ai_subtitle_generator.main video.mp4 -l tr"),
        ("Custom output", "python -m ai_subtitle_generator.main video.mp4 -o subs.srt"),
        ("Faster processing", "python -m ai_subtitle_generator.main video.mp4 -m tiny"),
        ("Verbose mode", "python -m ai_subtitle_generator.main video.mp4 -v"),
        ("High quality", "python -m ai_subtitle_generator.main video.mp4 -m large"),
        ("Help", "python -m ai_subtitle_generator.main --help"),
    ]
    
    for i, (desc, cmd) in enumerate(examples, 1):
        print(f"{i}. {desc}")
        print(f"   $ {cmd}\n")


def show_python_api_examples():
    """Show Python API usage examples"""
    print_header("Python API Examples")
    
    example = """
# Example 1: Simple processing
from ai_subtitle_generator.main import SubtitleGenerator

generator = SubtitleGenerator()
srt = generator.process("video.mp4")
print(f"Subtitles: {srt}")


# Example 2: With options
srt = generator.process(
    video_path="video.mp4",
    output_srt="subtitles.srt",
    language="tr",
    model_size="base"
)


# Example 3: Step-by-step processing
from ai_subtitle_generator.utils import extract_audio
from ai_subtitle_generator.transcription import transcribe_audio
from ai_subtitle_generator.subtitle import create_srt_file

audio = extract_audio("video.mp4")
segments = transcribe_audio(audio, language="tr")
srt = create_srt_file(segments, "output.srt")
    """
    
    print(example)


def show_directory_structure():
    """Show project directory structure"""
    print_header("Project Structure")
    
    structure = """
ai_subtitle_generator/
├── __init__.py
├── main.py                    ← Entry point (CLI & API)
├── audio/
│   ├── __init__.py
│   └── extractor.py           Audio extraction with FFmpeg
├── transcription/
│   ├── __init__.py
│   ├── whisper_transcriber.py Class-based API
│   └── transcribe_audio.py    Function-based API ← RECOMMENDED
├── subtitle/
│   ├── __init__.py
│   ├── generator.py           Legacy class-based API
│   └── generate_srt.py        Function-based API ← RECOMMENDED
└── utils/
    ├── __init__.py
    ├── logger.py              Centralized logging
    ├── config.py              Configuration management
    └── audio_utils.py         Audio utility functions

Supporting files:
├── requirements.txt           Dependencies
├── config.example.json        Configuration template
├── README.md                  Full documentation
└── CLI_GUIDE.md              CLI usage guide
    """
    
    print(structure)


def main():
    """Main test/demo function"""
    
    print("\n" + "█" * 70)
    print("█ AI SUBTITLE GENERATOR - TEST & DEMO SCRIPT")
    print("█" * 70)
    
    # Run tests
    test_imports()
    test_version()
    test_sample_srt_generation()
    
    # Show information
    show_directory_structure()
    show_cli_examples()
    show_python_api_examples()
    
    # Summary
    print_header("Next Steps")
    
    print("""
1. Prepare a video file (MP4, MKV, AVI, MOV, FLV, WMV, or WebM)

2. Run subtitle generation:
   python -m ai_subtitle_generator.main your_video.mp4

3. Output will be saved as your_video.srt

4. Use the SRT file with:
   - VLC Player
   - FFmpeg: ffmpeg -i video.mp4 -vf subtitles=subtitles.srt output.mp4
   - Video editors
   - Any video player that supports SRT files

For detailed help:
   python -m ai_subtitle_generator.main --help
   
See CLI_GUIDE.md for comprehensive documentation
    """)
    
    print("█" * 70 + "\n")


if __name__ == "__main__":
    main()
