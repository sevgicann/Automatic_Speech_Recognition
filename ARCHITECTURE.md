"""
AI Subtitle Generator - Complete Project Documentation

This document provides a comprehensive overview of the project structure,
how all components connect, and how to extend the system.
"""

# ==============================================================================
# PROJECT OVERVIEW
# ==============================================================================

"""
The AI Subtitle Generator is a complete video-to-subtitle conversion system.

The pipeline consists of three main stages:

    Video File
        ↓
    [1] Audio Extraction (FFmpeg)
        ↓
    Audio File (WAV)
        ↓
    [2] Transcription (Whisper)
        ↓
    Segments (timestamps + text)
        ↓
    [3] SRT Generation
        ↓
    Subtitle File (SRT)

Entry Points:
    - CLI: python -m ai_subtitle_generator.main video.mp4
    - API: SubtitleGenerator().process("video.mp4")
    - Modules: Individual functions for each step
"""


# ==============================================================================
# DIRECTORY STRUCTURE AND FILE RESPONSIBILITIES
# ==============================================================================

"""
ai_subtitle_generator/
│
├── __init__.py
│   └─ Package initialization, version info
│
├── main.py                          ★ MAIN ENTRY POINT
│   └─ Complete pipeline orchestration
│       • SubtitleGenerator class: Main control/error handling
│       • CLI argument parsing (argparse)
│       • Logging and progress display
│       • Temporary file management
│       • Exit codes and error handling
│
├── audio/                           AUDIO EXTRACTION MODULE
│   ├── __init__.py
│   │   └─ Exports AudioExtractor (class) and extract_audio (function)
│   └── extractor.py
│       └─ AudioExtractor class: Legacy object-oriented API
│           • Video format validation
│           • FFmpeg subprocess execution
│           • Audio quality configuration
│
├── transcription/                   SPEECH-TO-TEXT MODULE
│   ├── __init__.py
│       └─ Exports classes and functions
│   ├── whisper_transcriber.py
│   │   └─ WhisperTranscriber class: Legacy OOP interface
│   │       • Model loading
│   │       • Transcription execution
│   └── transcribe_audio.py          ★ RECOMMENDED FOR NEW CODE
│       └─ Function-based utilities:
│           • load_whisper_model(): Load Whisper model once
│           • transcribe_audio(): Transcribe single audio file
│           • transcribe_batch(): Process multiple files
│           • format_segments_as_text(): Format output
│           • get_transcription_stats(): Calculate statistics
│
├── subtitle/                        SUBTITLE GENERATION MODULE
│   ├── __init__.py
│   │   └─ Exports classes and functions
│   ├── generator.py
│   │   └─ SubtitleGenerator class: Legacy OOP interface
│   └── generate_srt.py              ★ RECOMMENDED FOR NEW CODE
│       └─ Function-based utilities:
│           • create_srt_file(): Main function (saves to disk)
│           • format_timestamp(): Convert seconds to SRT format
│           • wrap_text(): Wrap text for readability
│           • merge_segments(): Combine short segments
│           • read_srt_file(): Parse existing SRT files
│           • validate_srt_file(): Check SRT validity
│
└── utils/                           UTILITY MODULES
    ├── __init__.py
    │   └─ Exports utilities
    ├── logger.py
    │   └─ Logging configuration
    │       • Console and file logging
    │       • Centralized logger (get_logger)
    │       • Log directory creation
    ├── config.py
    │   └─ Configuration management
    │       • Default settings
    │       • JSON file loading
    │       • Dot-notation access
    └── audio_utils.py
        └─ Audio utility functions
            • extract_audio(): Main audio extraction function
            • extract_audio_batch(): Batch processing
"""


# ==============================================================================
# DATA FLOW AND MODULE INTERACTIONS
# ==============================================================================

"""
1. USER INTERACTION
   ├─ CLI: python -m ai_subtitle_generator.main video.mp4
   └─ API: SubtitleGenerator().process("video.mp4")

2. MAIN ENTRY (main.py)
   ├─ Parse CLI arguments (argparse)
   ├─ Create SubtitleGenerator instance
   ├─ Call process() method
   └─ Handle errors and exit codes

3. VIDEO VALIDATION
   ├─ Check file exists
   ├─ Validate format (.mp4, .mkv, .avi, etc.)
   └─ Return validation status

4. AUDIO EXTRACTION
   ├─ Call utils.audio_utils.extract_audio()
   ├─ Uses FFmpeg subprocess
   ├─ Creates temporary WAV file
   └─ Return audio file path

5. TRANSCRIPTION
   ├─ Load Whisper model
   ├─ Call transcription.transcribe_audio()
   ├─ Returns List[Tuple(start, end, text)]
   └─ Store segments in memory

6. SRT GENERATION
   ├─ Call subtitle.generate_srt.create_srt_file()
   ├─ Format timestamps (HH:MM:SS,mmm)
   ├─ Apply text wrapping
   ├─ Write to file
   └─ Return file path

7. CLEANUP
   ├─ Remove temporary files
   └─ Log completion
"""


# ==============================================================================
# MODULE RECOMMENDATIONS FOR DEVELOPERS
# ==============================================================================

"""
CLASS-BASED API (Legacy - Still Supported)
    Where: audio/extractor.py, transcription/whisper_transcriber.py
    When to use: Object state management, complex workflows
    Stability: Stable but less flexible
    
    Example:
        transcriber = WhisperTranscriber(model_size="base")
        segments = transcriber.transcribe("audio.wav")

FUNCTION-BASED API (Recommended)
    Where: utils/audio_utils.py, transcription/transcribe_audio.py, subtitle/generate_srt.py
    When to use: Simpler code, better reusability
    Benefits: Stateless, composable, easier testing
    
    Example:
        segments = transcribe_audio("audio.wav", model_size="base")
        srt = create_srt_file(segments, "output.srt")

MAIN PIPELINE
    Where: main.py SubtitleGenerator
    When to use: Complete end-to-end processing
    Features: Error handling, logging, progress tracking
    
    Example:
        gen = SubtitleGenerator()
        srt = gen.process("video.mp4", language="tr")
"""


# ==============================================================================
# CONFIGURATION AND DEFAULTS
# ==============================================================================

"""
Default Settings (from utils/config.py):

Audio Extraction:
    - format: "wav"
    - bitrate: "320k"

Whisper Model:
    - model_size: "base"           (Default: good speed/quality balance)
    - device: "auto"               (CUDA if available, else CPU)
    - compute_type: "auto"         (Best for device)
    - language: None               (Auto-detect)

Subtitle Generation:
    - format: "srt"
    - chars_per_line: 42           (Standard for readability)

Paths:
    - output: "./output"
    - temp: "./temp"

These can be overridden via:
    1. config.json file
    2. Command-line arguments
    3. Python API parameters
"""


# ==============================================================================
# EXTENSION POINTS
# ==============================================================================

"""
To extend the system:

1. ADD NEW AUDIO FORMAT SUPPORT
   File: audio/extractor.py
   Change: Add format to SUPPORTED_FORMATS set
   Example: SUPPORTED_FORMATS.add('.vob')

2. ADD NEW LANGUAGE SUPPORT
   File: main.py
   Change: Add to SUPPORTED_LANGUAGES dictionary
   Note: Whisper supports 99+ languages natively

3. ADD NEW SUBTITLE FORMAT
   File: subtitle/
   Create: format_vtt.py, format_ass.py, etc.
   Export: From __init__.py

4. ADD NEW TRANSCRIPTION SERVICE
   File: transcription/
   Create: transcribe_deepl.py, transcribe_google.py
   Interface: Match transcribe_audio() signature

5. ADD PREPROCESSING
   File: Create new module or add to audio/
   Use case: Video quality enhancement, audio cleaning

6. ADD POSTPROCESSING
   File: Create new module or add to subtitle/
   Use case: Translation, grammar correction, formatting

7. ADD BATCH PROCESSING FEATURES
   File: main.py
   Change: Extend SubtitleGenerator class
   Consider: Progress bars, parallel processing
"""


# ==============================================================================
# DEPENDENCIES AND VERSIONS
# ==============================================================================

"""
Core Dependencies:
    - faster-whisper==0.9.1    (Speech-to-text)
    - ffmpeg                   (Audio extraction, system requirement)

Optional Dependencies:
    - ffmpeg-python==0.2.1     (FFmpeg Python wrapper)
    - numpy==1.24.3            (Numerical computing)
    - pydub==0.25.1            (Audio processing)

Version Compatibility:
    - Python: 3.8+
    - faster-whisper: Latest (0.9.1+)
    - FFmpeg: 4.0+

GPU Support:
    - CUDA: Optional, auto-detected
    - cuDNN: Required for CUDA
    - No CUDA: Falls back to CPU
"""


# ==============================================================================
# ERROR HANDLING STRATEGY
# ==============================================================================

"""
Error Handling Flow:

1. INPUT VALIDATION
   ├─ File exists check
   ├─ Format validation
   └─ Path normalization

2. SUBPROCESS ERRORS
   ├─ FFmpeg not found → FileNotFoundError
   ├─ FFmpeg execution failure → RuntimeError
   └─ Timeout → TimeoutError

3. MODEL LOADING
   ├─ Invalid model size → ValueError
   ├─ Model download failure → RuntimeError
   └─ Insufficient memory → MemoryError

4. TRANSCRIPTION ERRORS
   ├─ Corrupted audio → RuntimeError
   ├─ Unsupported format → ValueError
   └─ Processing timeout → TimeoutError

5. FILE GENERATION
   ├─ Permission denied → IOError
   ├─ Disk full → IOError
   └─ Invalid path → ValueError

Recovery Strategy:
    - Temporary files cleaned up on error
    - Meaningful error messages logged
    - Stack traces available in verbose mode
    - Exit codes follow Unix conventions
"""


# ==============================================================================
# LOGGING AND DEBUGGING
# ==============================================================================

"""
Logging System (utils/logger.py):
    - Centralized logging via get_logger()
    - Console output (INFO level)
    - File output (DEBUG level)
    - Log location: ./logs/app.log

Debug Modes:
    1. Enable verbose CLI: -v or --verbose
       Shows: All log levels, detailed progress
    
    2. Direct logger usage:
       from ai_subtitle_generator.utils import get_logger
       logger = get_logger(__name__)
       logger.debug("Debug message")

Log Levels:
    - DEBUG: Detailed info (file only)
    - INFO: General info (console + file)
    - WARNING: Warnings (console + file)
    - ERROR: Errors (console + file)

Performance Tracking:
    - Time elapsed displayed in summary
    - File sizes logged at each step
    - Segment counts and duration tracked
"""


# ==============================================================================
# TESTING AND VALIDATION
# ==============================================================================

"""
Unit Testing Ideas:
    1. Audio extraction with mock FFmpeg
    2. Segment parsing and validation
    3. Timestamp formatting accuracy
    4. Text wrapping logic
    5. SRT file format validation

Integration Testing:
    1. End-to-end pipeline with small video
    2. Language detection accuracy
    3. Model loading and caching
    4. Error recovery and cleanup

Test Coverage:
    - Run demo.py: Tests imports and basic functionality
    - Test CLI: python -m ai_subtitle_generator.main --help
    - Test API: Create sample SRT programmatically

Validation Tools:
    - run demo.py for quick tests
    - Check logs/app.log for detailed trace
    - Inspect generated .srt files for correctness
"""


# ==============================================================================
# DEPLOYMENT AND DISTRIBUTION
# ==============================================================================

"""
Package Distribution:
    1. Create distribution: python setup.py sdist bdist_wheel
    2. Upload to PyPI: twine upload dist/*
    3. Install globally: pip install ai-subtitle-generator

Docker Deployment:
    1. Create Dockerfile with FFmpeg + Python dependencies
    2. Install faster-whisper in container
    3. Mount video and output directories
    4. Run container with CLI arguments

Standalone Executable:
    1. Use PyInstaller: pyinstaller --onefile main.py
    2. Bundle FFmpeg
    3. Create installer (NSIS, InnoSetup, etc.)

Cloud Deployment:
    1. Lambda/Cloud Functions: Limited by timeout
    2. Batch Processing: Better for large workloads
    3. Container Services: Kubernetes, ECS
"""


# ==============================================================================
# PERFORMANCE OPTIMIZATION
# ==============================================================================

"""
Optimization Strategies:

1. MODEL SELECTION
   tiny → fast processing, lower quality
   base → balanced (default)
   large → slower, better quality
   
   Memory usage:
   tiny: 1GB RAM, 39M params
   large: 4GB+ RAM, 1.5B params

2. GPU ACCELERATION
   - GPU: 10-50x faster than CPU
   - Requirements: CUDA, cuDNN, sufficient VRAM
   - Auto-detected if available

3. BATCH PROCESSING
   - Load model once, process multiple files
   - Sequential processing (queue-based)
   - Consider parallel processing for very large batches

4. VIDEO PREPROCESSING
   - Reduce resolution before processing
   - Extract only audio segments needed
   - Improve audio quality (denoise, normalize)

5. CACHING
   - Models cached after first download
   - Cache location: ~/.cache/huggingface/
   - Can be cleared to save space

Benchmarks:
   - 1 hour video on CPU (base model): ~30-60 minutes
   - 1 hour video on GPU (large model): ~5-10 minutes
   - Audio extraction: ~5 minutes (depends on codec)
"""


# ==============================================================================
# TROUBLESHOOTING GUIDE
# ==============================================================================

"""
Common Issues and Solutions:

ISSUE: "FFmpeg not found"
SOLUTION:
    1. Install FFmpeg from https://ffmpeg.org/download.html
    2. Add to system PATH
    3. Verify: ffmpeg -version

ISSUE: "Module not found" after pip install
SOLUTION:
    1. Check Python version: python --version (need 3.8+)
    2. Verify pip install worked: pip list | grep faster-whisper
    3. Check virtual environment is activated

ISSUE: "Out of memory" during transcription
SOLUTION:
    1. Use tiny or base model instead of large
    2. Close other applications
    3. Increase virtual memory / swap
    4. Process shorter videos

ISSUE: "Transcription inaccuracy"
SOLUTION:
    1. Use larger model (-m large)
    2. Specify correct language (-l [code])
    3. Ensure good audio quality
    4. Check for background noise

ISSUE: "Very slow processing"
SOLUTION:
    1. Use smaller model (-m tiny)
    2. Enable GPU if available
    3. Reduce video resolution first
    4. Check disk space for temp files

View Logs:
    tail -f ./logs/app.log        (Linux/Mac)
    Get-Content ./logs/app.log    (Windows PowerShell)

Enable Debug Mode:
    python -m ai_subtitle_generator.main video.mp4 -v 2>&1 | tee debug.log
"""


# ==============================================================================
# CONTRIBUTING GUIDELINES
# ==============================================================================

"""
How to Contribute:

1. CODE STYLE
   - Follow PEP 8
   - Use type hints for all functions
   - Add docstrings to all public functions
   - Format: Google-style docstrings

2. TESTING
   - Test all edge cases
   - Include error scenarios
   - Run demo.py before submitting
   - Check logs for errors

3. DOCUMENTATION
   - Update README.md if changing APIs
   - Add examples for new features
   - Keep CLI_GUIDE.md current
   - Document new modules in this file

4. COMMITS
   - Clear commit messages
   - Reference issues if applicable
   - One feature per commit
   - Test before committing

5. PULL REQUESTS
   - Describe changes clearly
   - Link to related issues
   - Include test results
   - Update CHANGELOG
"""

if __name__ == "__main__":
    print(__doc__)
