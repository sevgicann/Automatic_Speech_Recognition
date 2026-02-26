"""
CLI Usage Guide for AI Subtitle Generator

This document shows how to use the command-line interface to generate subtitles.
"""

# ==============================================================================
# BASIC USAGE
# ==============================================================================

"""
Quick Start:
    python -m ai_subtitle_generator.main video.mp4

This will:
    1. Extract audio from video.mp4
    2. Auto-detect the language
    3. Transcribe the audio using the "base" Whisper model
    4. Generate video.srt subtitle file
"""


# ==============================================================================
# COMMAND-LINE ARGUMENTS
# ==============================================================================

"""
Positional Arguments:
    video                Path to the input video file
                         (required)

Optional Arguments:
    -o, --output FILE    Path to output SRT file
                         Default: <video_name>.srt
    
    -l, --language LANG  Language code for transcription
                         Default: auto-detect
                         Examples: en, tr, es, fr, de, zh, ja, ko
    
    -m, --model SIZE     Whisper model size
                         Default: base
                         Options: tiny, base, small, medium, large
    
    -v, --verbose        Enable verbose logging
                         Shows detailed progress and debug info
    
    --version            Show version information
    
    -h, --help           Show help message
"""


# ==============================================================================
# EXAMPLES
# ==============================================================================

"""
EXAMPLE 1: Basic Usage (Auto-detect language)
    python -m ai_subtitle_generator.main movie.mp4
    
    Output: movie.srt

EXAMPLE 2: Specify Output File
    python -m ai_subtitle_generator.main movie.mp4 -o subtitles.srt
    
    Output: subtitles.srt

EXAMPLE 3: Turkish Language
    python -m ai_subtitle_generator.main turkish_video.mp4 -l tr
    
    Output: turkish_video.srt (with Turkish transcription)

EXAMPLE 4: English with Custom Output
    python -m ai_subtitle_generator.main presentation.mp4 -o slides.srt -l en
    
    Output: slides.srt (English transcription)

EXAMPLE 5: French with Smaller Model (Faster)
    python -m ai_subtitle_generator.main french_video.mp4 -l fr -m tiny
    
    Uses tiny model for faster processing (lower quality)

EXAMPLE 6: German with Larger Model (Better Quality)
    python -m ai_subtitle_generator.main german_video.mp4 -l de -m large
    
    Uses large model for better quality (slower processing)

EXAMPLE 7: Verbose Output
    python -m ai_subtitle_generator.main movie.mp4 -v
    
    Displays detailed progress and debug information

EXAMPLE 8: Multiple Videos (Batch)
    for video in *.mp4; do
        python -m ai_subtitle_generator.main "$video"
    done
    
    Generates subtitles for all MP4 files in directory

EXAMPLE 9: Spanish with Specific Output Directory
    python -m ai_subtitle_generator.main movie.mp4 -l es -o ./output/subs.srt
    
    Note: Creates output directory if it doesn't exist
"""


# ==============================================================================
# SUPPORTED LANGUAGES
# ==============================================================================

"""
Common Language Codes:
    en  - English
    tr  - Turkish
    es  - Spanish
    fr  - French
    de  - German
    it  - Italian
    pt  - Portuguese
    ru  - Russian
    zh  - Chinese (Simplified)
    ja  - Japanese
    ko  - Korean
    ar  - Arabic
    hi  - Hindi
    
Full list available at: https://github.com/openai/whisper/blob/main/whisper/tokenizer.py
"""


# ==============================================================================
# MODEL SIZES: SPEED vs QUALITY
# ==============================================================================

"""
Model Comparison:

    Size     | Parameters | Speed    | Quality | Memory
    ---------|------------|----------|---------|--------
    tiny     | 39M        | Fastest  | Lower   | Low
    base     | 140M       | Fast     | Good    | Medium  ← Default
    small    | 244M       | Medium   | Better  | Medium
    medium   | 769M       | Slow     | Very Good | High
    large    | 1550M      | Slowest  | Excellent | Very High

Choose based on your needs:
    - Real-time processing: Use 'tiny'
    - Balance speed/quality: Use 'base' or 'small'
    - Best quality: Use 'large'
    - Limited memory: Use 'tiny'
"""


# ==============================================================================
# SUPPORTED VIDEO FORMATS
# ==============================================================================

"""
Supported Video Formats:
    .mp4, .mkv, .avi, .mov, .flv, .wmv, .webm, .m4v, .3gp

Note: Your system must have FFmpeg installed to extract audio.
Download FFmpeg: https://ffmpeg.org/download.html
"""


# ==============================================================================
# ERROR MESSAGES AND SOLUTIONS
# ==============================================================================

"""
ERROR: "Video file not found: ..."
    Solution: Verify the video file path is correct
    Example: python -m ai_subtitle_generator.main "C:/path/to/video.mp4"

ERROR: "Unsupported video format: ..."
    Solution: Convert video to supported format (mp4, mkv, avi, mov, etc.)
    Example: ffmpeg -i input.webm -c:v libx264 output.mp4

ERROR: "FFmpeg not found"
    Solution: Install FFmpeg and add to system PATH
    Download: https://ffmpeg.org/download.html
    Windows: Add FFmpeg bin directory to PATH

ERROR: "Failed to transcribe audio"
    Solution: 
        1. Try with smaller model: -m tiny
        2. Try specifying language: -l en
        3. Check audio quality
        4. Ensure sufficient disk space for model downloads

ERROR: "Out of memory"
    Solution: Use smaller model size (-m tiny or base)
    Or reduce video resolution/quality before processing
"""


# ==============================================================================
# OUTPUT INFORMATION
# ==============================================================================

"""
The generated SRT file contains:
    - Sequential subtitle numbers (1, 2, 3, ...)
    - Timestamps in format: HH:MM:SS,mmm --> HH:MM:SS,mmm
    - Transcribed text (wrapped at 50 characters per line)
    - Blank lines between subtitles

Example SRT file content:
    1
    00:00:00,000 --> 00:00:02,500
    Hello, welcome to this video
    
    2
    00:00:02,500 --> 00:00:05,000
    about subtitle generation
    
    3
    00:00:05,000 --> 00:00:08,500
    This is how it works
"""


# ==============================================================================
# PERFORMANCE TIPS
# ==============================================================================

"""
For Faster Processing:
    1. Use smaller model: -m tiny
    2. Auto-detect language (no -l flag)
    3. Reduce video resolution first
    4. Use GPU if available (requires CUDA)

For Better Quality:
    1. Use larger model: -m large
    2. Specify correct language: -l [language]
    3. Ensure good audio quality
    4. Use longer segments (more context)

For Batch Processing:
    1. Load model once if possible
    2. Process videos sequentially
    3. Use 'tiny' model for speed
    4. Consider parallel processing

System Requirements:
    - CPU: Multi-core recommended (4+ cores)
    - RAM: 4GB minimum, 8GB+ recommended
    - Storage: 1-4GB for models
    - FFmpeg: Required for audio extraction
"""


# ==============================================================================
# PYTHON API USAGE
# ==============================================================================

"""
You can also use the subtitle generator from Python code:

    from ai_subtitle_generator.main import SubtitleGenerator
    
    # Create generator
    generator = SubtitleGenerator(verbose=True)
    
    # Process video
    srt_path = generator.process(
        video_path="video.mp4",
        output_srt="output.srt",
        language="tr",
        model_size="base"
    )
    
    print(f"Subtitles saved to: {srt_path}")
"""


# ==============================================================================
# LOGGING
# ==============================================================================

"""
Logging Information:

Logs are saved to: ./logs/app.log

To view logs:
    tail -f ./logs/app.log          (Linux/Mac)
    Get-Content ./logs/app.log      (PowerShell/Windows)

Enable verbose logging:
    python -m ai_subtitle_generator.main video.mp4 -v

Verbose mode shows:
    - Detailed processing steps
    - File sizes and timings
    - Language detection results
    - Model loading information
    - Full error traces
"""


# ==============================================================================
# COMMON WORKFLOWS
# ==============================================================================

"""
Workflow 1: Quick Subtitles
    Command: python -m ai_subtitle_generator.main video.mp4
    Time: ~2-5 minutes (depends on video length)
    Quality: Good
    
Workflow 2: High-Quality Subtitles
    Command: python -m ai_subtitle_generator.main video.mp4 -m large
    Time: ~10-30 minutes
    Quality: Excellent
    
Workflow 3: Specific Language
    Command: python -m ai_subtitle_generator.main video.mp4 -l tr
    Time: ~2-5 minutes
    Best for: Videos in specific language
    
Workflow 4: Batch Processing All Videos
    Linux/Mac:
        for f in *.mp4; do
            python -m ai_subtitle_generator.main "$f"
        done
    
    Windows (PowerShell):
        Get-ChildItem *.mp4 | ForEach-Object {
            python -m ai_subtitle_generator.main $_.FullName
        }

Workflow 5: Custom Output Directory
    Command: mkdir output
             python -m ai_subtitle_generator.main video.mp4 -o ./output/subs.srt
    
Workflow 6: Debug Failed Transcription
    Command: python -m ai_subtitle_generator.main video.mp4 -v
    Then check ./logs/app.log for error details
"""


# ==============================================================================
# TROUBLESHOOTING
# ==============================================================================

"""
Issue: Transcription is inaccurate
    Solution:
        1. Try with larger model (-m small or medium)
        2. Specify correct language (-l [code])
        3. Check audio quality in video
        4. Use clean/clear audio if possible

Issue: Processing is too slow
    Solution:
        1. Use smaller model (-m tiny)
        2. Reduce video resolution
        3. Use GPU if available
        4. Process shorter videos

Issue: Memory errors
    Solution:
        1. Use tiny model (-m tiny)
        2. Restart system to free memory
        3. Close other applications
        4. Split long video into segments

Issue: File permission errors
    Solution:
        1. Run with proper permissions
        2. Check output directory is writable
        3. Ensure temp directory has space

Issue: FFmpeg errors
    Solution:
        1. Install FFmpeg: https://ffmpeg.org/download.html
        2. Add to system PATH
        3. Verify installation: ffmpeg -version
        4. Check video file integrity
"""

if __name__ == "__main__":
    print(__doc__)
