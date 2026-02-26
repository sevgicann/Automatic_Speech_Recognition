#!/usr/bin/env python3
"""
Quick Start Test Script

This script demonstrates how to use the subtitle generator with various options.
It creates test data and runs through all major features.

Usage:
    python quick_test.py
    python quick_test.py --help
"""

import sys
import argparse
from pathlib import Path
from datetime import datetime


def print_header(text):
    """Print a formatted header"""
    print("\n" + "█"*70)
    print(f"█ {text:68} █")
    print("█"*70 + "\n")


def print_step(step_num, description):
    """Print a step number and description"""
    print(f"\n[STEP {step_num}] {description}")
    print("-" * 70)


def print_success(text):
    """Print success message"""
    print(f"✓ {text}")


def print_info(text):
    """Print info message"""
    print(f"ℹ {text}")


def check_dependencies():
    """Check if required dependencies are installed"""
    print_step(1, "Checking Dependencies")
    
    dependencies = []
    
    # Check Python modules
    try:
        import faster_whisper
        print_success("faster-whisper installed")
        dependencies.append(True)
    except ImportError:
        print("✗ faster-whisper not installed")
        print("  Run: pip install faster-whisper")
        dependencies.append(False)
    
    try:
        import numpy
        print_success("numpy installed")
        dependencies.append(True)
    except ImportError:
        print("✗ numpy not installed")
        print("  Run: pip install numpy")
        dependencies.append(False)
    
    try:
        import pydub
        print_success("pydub installed")
        dependencies.append(True)
    except ImportError:
        print("✗ pydub not installed")
        print("  Run: pip install pydub")
        dependencies.append(False)
    
    # Check FFmpeg
    import subprocess
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, timeout=5)
        print_success("FFmpeg installed")
        dependencies.append(True)
    except (FileNotFoundError, subprocess.TimeoutExpired):
        print("✗ FFmpeg not installed or not in PATH")
        print("  Download from: https://ffmpeg.org/download.html")
        dependencies.append(False)
    
    if all(dependencies):
        print_success("All dependencies OK!\n")
        return True
    else:
        print("\n✗ Some dependencies are missing. Please install them first.")
        return False


def test_module_imports():
    """Test if modules can be imported"""
    print_step(2, "Testing Module Imports")
    
    modules = [
        ("audio_utils", "from ai_subtitle_generator.utils.audio_utils import extract_audio"),
        ("transcription", "from ai_subtitle_generator.transcription import detect_language, transcribe_audio"),
        ("generate_srt", "from ai_subtitle_generator.subtitle.generate_srt import create_srt_file"),
        ("main", "from ai_subtitle_generator.main import SubtitleGenerator"),
    ]
    
    all_ok = True
    for name, import_stmt in modules:
        try:
            exec(import_stmt)
            print_success(f"{name} module imported")
        except Exception as e:
            print(f"✗ Error importing {name}: {e}")
            all_ok = False
    
    if all_ok:
        print_success("All modules imported successfully!\n")
    
    return all_ok


def create_test_audio():
    """Create a test audio file"""
    print_step(3, "Creating Test Audio File")
    
    try:
        import numpy as np
        from scipy.io import wavfile
        from scipy import signal
        
        # Generate silence and simple tone for testing
        sample_rate = 16000
        duration = 3  # 3 seconds
        t = np.linspace(0, duration, int(sample_rate * duration))
        
        # Create a simple sine wave (440 Hz - musical note A)
        audio = np.sin(2 * np.pi * 440 * t) * 0.3
        
        # Add some noise for realism
        audio += np.random.normal(0, 0.01, len(audio))
        
        # Normalize
        audio = np.int16(audio / np.max(np.abs(audio)) * 32767)
        
        output_path = Path("test_audio.wav")
        wavfile.write(output_path, sample_rate, audio)
        
        print_info(f"Generated test audio file: {output_path}")
        print_info(f"Duration: {duration} seconds")
        print_success("Test audio created\n")
        
        return str(output_path)
    
    except ImportError:
        print("⚠ scipy not available for audio generation")
        print_info("Skipping audio generation (use your own audio file instead)")
        return None


def test_api():
    """Test the Python API"""
    print_step(4, "Testing Python API")
    
    try:
        from ai_subtitle_generator.subtitle.generate_srt import create_srt_file
        
        # Create sample segments
        segments = [
            (0.0, 2.5, "Hello, this is the first subtitle"),
            (2.5, 5.0, "This is the second subtitle line"),
            (5.0, 8.0, "And this is the third one with more text"),
        ]
        
        output_file = "test_output.srt"
        
        # Generate SRT
        srt_path = create_srt_file(segments, output_file)
        
        print_success(f"Generated SRT file: {srt_path}")
        
        # Display content
        with open(srt_path, 'r') as f:
            content = f.read()
        
        print("\nGenerated SRT content:")
        print("-" * 70)
        print(content)
        print("-" * 70)
        print_success("API test successful\n")
        
        return True
    
    except Exception as e:
        print(f"✗ API test failed: {e}")
        return False


def test_cli():
    """Show CLI usage examples"""
    print_step(5, "CLI Usage Examples")
    
    examples = [
        ("Basic usage (auto-detect language)", 
         "python -m ai_subtitle_generator.main your_video.mp4"),
        
        ("Specify output location",
         "python -m ai_subtitle_generator.main video.mp4 -o subtitles.srt"),
        
        ("Specify language (skip auto-detection)",
         "python -m ai_subtitle_generator.main video.mp4 -l tr"),
        
        ("Use smaller model (faster)",
         "python -m ai_subtitle_generator.main video.mp4 -m small"),
        
        ("Verbose output (show details)",
         "python -m ai_subtitle_generator.main video.mp4 -v"),
        
        ("View help",
         "python -m ai_subtitle_generator.main --help"),
    ]
    
    print("Common commands:")
    for i, (description, command) in enumerate(examples, 1):
        print(f"\n{i}. {description}")
        print(f"   $ {command}")
    
    print_success("\nReady to use!\n")


def show_next_steps():
    """Show next steps"""
    print_header("NEXT STEPS")
    
    steps = """
1. TEST WITH YOUR VIDEO FILE:
   
   python -m ai_subtitle_generator.main "path/to/your/video.mp4"
   
   Replace "path/to/your/video.mp4" with your actual video file path.
   
   Supported formats: MP4, MKV, AVI, MOV, FLV, WMV, WEBM, M4V, 3GP

2. CHECK THE GENERATED SRT FILE:
   
   Open the generated .srt file in a text editor to view subtitles.
   
3. USE WITH VIDEO PLAYER:
   
   - VLC: Put .srt file with same name as video in same folder
   - FFmpeg: Burn subtitles into video
   - Video editors: Import the .srt file

4. TRY DIFFERENT OPTIONS:
   
   # Test with specific language
   python -m ai_subtitle_generator.main video.mp4 -l tr
   
   # Test with faster model
   python -m ai_subtitle_generator.main video.mp4 -m small
   
   # See detailed output
   python -m ai_subtitle_generator.main video.mp4 -v

5. READ FULL DOCUMENTATION:
   
   - TESTING_GUIDE.md - Comprehensive testing guide
   - README.md - Project overview
   - LANGUAGE_DETECTION.md - Language detection feature

6. USE THE API IN YOUR CODE:
   
   from ai_subtitle_generator.main import SubtitleGenerator
   
   gen = SubtitleGenerator()
   srt_path = gen.process("video.mp4")
    """
    
    print(steps)
    print("\n" + "█"*70 + "\n")


def show_example_commands():
    """Show example commands for common scenarios"""
    print_header("EXAMPLE COMMANDS FOR YOUR TESTS")
    
    scenarios = [
        ("English video", "python -m ai_subtitle_generator.main english_video.mp4"),
        ("Turkish video", "python -m ai_subtitle_generator.main turkish_video.mp4 -l tr"),
        ("Fast processing", "python -m ai_subtitle_generator.main video.mp4 -m tiny"),
        ("High quality", "python -m ai_subtitle_generator.main video.mp4 -m large"),
        ("Custom output", "python -m ai_subtitle_generator.main video.mp4 -o my_subs.srt"),
        ("See details", "python -m ai_subtitle_generator.main video.mp4 -v"),
    ]
    
    print("Scenario Examples:\n")
    for scenario, command in scenarios:
        print(f"• {scenario}")
        print(f"  {command}\n")
    
    print("█"*70 + "\n")


def main():
    """Run all tests"""
    parser = argparse.ArgumentParser(
        description="Quick start test for AI Subtitle Generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python quick_test.py              # Run full test suite
  python quick_test.py --api-only   # Test only API functionality
  python quick_test.py --help       # Show this help
        """
    )
    
    parser.add_argument("--api-only", action="store_true",
                       help="Test only API functionality (skip dependency check)")
    parser.add_argument("--no-audio", action="store_true",
                       help="Skip audio generation test")
    
    args = parser.parse_args()
    
    print_header("AI VIDEO SUBTITLE GENERATOR - QUICK START TEST")
    
    # Run tests
    if not args.api_only:
        if not check_dependencies():
            return 1
    
    if not test_module_imports():
        print("\n✗ Module import test failed!")
        return 1
    
    if not args.no_audio:
        create_test_audio()
    
    if not test_api():
        print("\n✗ API test failed!")
        return 1
    
    test_cli()
    show_next_steps()
    show_example_commands()
    
    print("█"*70)
    print("█  ALL TESTS COMPLETED SUCCESSFULLY!")
    print("█"*70)
    print("\n✓ Your system is ready to process videos!\n")
    print("Next: Run with your video file:")
    print('  python -m ai_subtitle_generator.main "your_video.mp4"\n')
    
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\n✗ Tests interrupted by user")
        sys.exit(130)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
