"""
QUICKSTART GUIDE - AI Subtitle Generator

Get started in 5 minutes!
"""

# ==============================================================================
# INSTALLATION (1 minute)
# ==============================================================================

# 1. Install Python dependencies
pip install -r requirements.txt

# 2. Install FFmpeg (system requirement)
# Windows: Download from https://ffmpeg.org/download.html
# macOS: brew install ffmpeg
# Linux: apt-get install ffmpeg

# 3. Verify installation
ffmpeg -version
python -c "import faster_whisper; print('OK')"


# ==============================================================================
# BASIC USAGE (5 minutes)
# ==============================================================================

# 1. Prepare a video file (any format: MP4, MKV, AVI, MOV, etc.)

# 2. Generate subtitles
python -m ai_subtitle_generator.main your_video.mp4

# 3. Wait for processing
# - Extracts audio (~1 min)
# - Transcribes (~2-10 min depending on video length and model)
# - Generates SRT (~10 sec)

# 4. Use the subtitle file
# Open "your_video.srt" in your video player
# Or use with FFmpeg: ffmpeg -i your_video.mp4 -vf subtitles=your_video.srt output.mp4


# ==============================================================================
# COMMON COMMANDS
# ==============================================================================

# Turkish video
python -m ai_subtitle_generator.main video.mp4 -l tr

# Faster processing (lower quality)
python -m ai_subtitle_generator.main video.mp4 -m tiny

# Better quality (slower)
python -m ai_subtitle_generator.main video.mp4 -m large

# Custom output location
python -m ai_subtitle_generator.main video.mp4 -o ./subtitles/subs.srt

# Multiple files
for f in *.mp4; do
    python -m ai_subtitle_generator.main "$f"
done

# Help
python -m ai_subtitle_generator.main --help


# ==============================================================================
# PYTHON API USAGE
# ==============================================================================

from ai_subtitle_generator.main import SubtitleGenerator

# Create instance
gen = SubtitleGenerator()

# Process video
srt_path = gen.process(
    video_path="video.mp4",
    output_srt="subtitles.srt",
    language="tr",      # Optional: auto-detect if None
    model_size="base"   # tiny, base, small, medium, large
)

print(f"Done! Subtitles: {srt_path}")


# ==============================================================================
# WHAT YOU GET
# ==============================================================================

# Input: any_video.mp4
#   ↓
# Output: any_video.srt
#
# Example SRT content:
# 1
# 00:00:00,000 --> 00:00:02,500
# Welcome to the video
#
# 2
# 00:00:02,500 --> 00:00:05,000
# This is a subtitle
#


# ==============================================================================
# TROUBLESHOOTING
# ==============================================================================

# Problem: "FFmpeg not found"
# Solution: Install FFmpeg and add to PATH
# https://ffmpeg.org/download.html

# Problem: "Out of memory"
# Solution: Use -m tiny for smaller model
# python -m ai_subtitle_generator.main video.mp4 -m tiny

# Problem: "Bad transcription quality"
# Solution: Use larger model
# python -m ai_subtitle_generator.main video.mp4 -m large

# Problem: Need help?
# See detailed guides:
#   - CLI_GUIDE.md (command-line reference)
#   - ARCHITECTURE.md (technical details)
#   - README.md (full documentation)
#   - demo.py (tests and examples)


# ==============================================================================
# KEY COMMANDS CHEAT SHEET
# ==============================================================================

"""
CLI Installation:
    pip install -r requirements.txt
    ffmpeg -version  # Verify FFmpeg

Basic:
    python -m ai_subtitle_generator.main video.mp4

Options:
    -l/--language LANG          Language code (en, tr, es, fr, de, etc.)
    -m/--model SIZE             Model (tiny, base, small, medium, large)
    -o/--output FILE            Output SRT path
    -v/--verbose                Verbose logging
    --help                      Show help

Examples:
    # Turkish
    python -m ai_subtitle_generator.main v.mp4 -l tr
    
    # Fast
    python -m ai_subtitle_generator.main v.mp4 -m tiny
    
    # Quality
    python -m ai_subtitle_generator.main v.mp4 -m large
    
    # Custom output
    python -m ai_subtitle_generator.main v.mp4 -o out.srt

Python API:
    from ai_subtitle_generator.main import SubtitleGenerator
    gen = SubtitleGenerator()
    srt = gen.process("video.mp4", language="tr")
"""

# ==============================================================================
# TEST AND VERIFY
# ==============================================================================

# Run demo to test everything
python demo.py

# This will:
# ✓ Test all imports
# ✓ Generate sample SRT
# ✓ Show project structure
# ✓ Display usage examples


# ==============================================================================
# NEXT STEPS
# ==============================================================================

# 1. Run a quick test
#    python demo.py

# 2. Process your first video
#    python -m ai_subtitle_generator.main your_video.mp4

# 3. Read detailed docs
#    - See README.md for full features
#    - See CLI_GUIDE.md for all options
#    - See ARCHITECTURE.md for technical details

# 4. Integrate into your workflow
#    - Use the Python API for programmatic access
#    - Batch process multiple files
#    - Automate subtitle generation

print(__doc__)
