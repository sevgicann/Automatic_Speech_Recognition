# AI Subtitle Generator

An AI-powered video subtitle generator using OpenAI's Whisper model (faster-whisper) and FFmpeg.

## Features

- 🎬 Extracts audio from various video formats (MP4, MKV, AVI, MOV, FLV, WMV, WebM)
- 🎤 High-accuracy speech-to-text transcription using faster-whisper
- 📝 Generates clean, formatted SRT subtitle files
- 🚀 Fast processing with GPU support
- 🔧 Modular and extensible architecture
- 🌍 Multi-language support

## Project Structure

```
ai_subtitle_generator/
├── __init__.py                 # Package initialization
├── main.py                     # Main entry point and pipeline
├── audio/
│   ├── __init__.py
│   └── extractor.py           # FFmpeg-based audio extraction
├── transcription/
│   ├── __init__.py
│   └── whisper_transcriber.py # Whisper model integration
├── subtitle/
│   ├── __init__.py
│   └── generator.py           # SRT subtitle file generation
└── utils/
    ├── __init__.py
    ├── logger.py              # Logging configuration
    └── config.py              # Configuration management
```

## Installation

### Prerequisites

- Python 3.8+
- FFmpeg (download from https://ffmpeg.org/download.html)

### Setup

1. Clone or download the project
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Verify FFmpeg is installed:

```bash
ffmpeg -version
```

## Usage

### Command-Line Interface (CLI)

```bash
python -m ai_subtitle_generator.main <video_file> [OPTIONS]
```

#### Basic Usage

```bash
# Auto-detect language and save to <video_name>.srt
python -m ai_subtitle_generator.main video.mp4

# Specify output file
python -m ai_subtitle_generator.main video.mp4 --output subtitles.srt

# Specify language
python -m ai_subtitle_generator.main video.mp4 --language tr

# Use smaller model for faster processing
python -m ai_subtitle_generator.main video.mp4 --model tiny

# Enable verbose output
python -m ai_subtitle_generator.main video.mp4 --verbose
```

#### CLI Arguments

```
Positional Arguments:
  video                 Path to input video file (required)

Optional Arguments:
  -o, --output FILE     Output SRT file path (default: <video_name>.srt)
  -l, --language LANG   Language code (default: auto-detect)
                        Examples: en, tr, es, fr, de, zh, ja, ko
  -m, --model SIZE      Model size (default: base)
                        Options: tiny, base, small, medium, large
  -v, --verbose         Enable verbose logging
  --version             Show version
  -h, --help            Show help message
```

#### Examples

```bash
# Turkish video
python -m ai_subtitle_generator.main turkish_video.mp4 -l tr

# High quality English subtitles (slower)
python -m ai_subtitle_generator.main video.mp4 -l en -m large

# Quick processing (lower quality)
python -m ai_subtitle_generator.main video.mp4 -m tiny

# Custom output location
python -m ai_subtitle_generator.main video.mp4 -o ./output/subs.srt

# Batch process all MP4 files
for f in *.mp4; do
    python -m ai_subtitle_generator.main "$f"
done
```

### Python API

```python
from ai_subtitle_generator.main import SubtitleGenerator

# Create generator instance
generator = SubtitleGenerator(verbose=True)

# Process video
srt_path = generator.process(
    video_path="input.mp4",
    output_srt="output.srt",
    language="tr",        # Auto-detect if None
    model_size="base"     # Options: tiny, base, small, medium, large
)

print(f"Subtitles saved to: {srt_path}")
```

### Language Detection

The system automatically detects the audio language if not specified. You can also:

```python
from ai_subtitle_generator.transcription import detect_language, transcribe_audio

# Explicitly detect language
language_code, probabilities = detect_language("audio.wav")
print(f"Detected: {language_code}")
print(f"Confidence: {probabilities[language_code]:.1%}")

# Auto-detect during transcription (recommended)
segments = transcribe_audio("audio.wav")  # Language auto-detected

# Manual override (skip auto-detection)
segments = transcribe_audio("audio.wav", language="tr")  # Force Turkish
```

Supported languages include:
- English (en), Turkish (tr), Spanish (es), French (fr), German (de)
- Italian (it), Portuguese (pt), Russian (ru), Chinese (zh), Japanese (ja)
- Korean (ko), Arabic (ar), Hindi (hi), and 90+ more languages

### Module-Based API

For more granular control, use individual modules:

```python
from ai_subtitle_generator.utils import extract_audio
from ai_subtitle_generator.transcription import transcribe_audio
from ai_subtitle_generator.subtitle import create_srt_file

# Step 1: Extract audio
audio = extract_audio("video.mp4", output_path="audio.wav")

# Step 2: Transcribe (auto-loads model)
segments = transcribe_audio(audio, language="tr")

# Step 3: Generate SRT
srt_file = create_srt_file(segments, "output.srt")
```

## Configuration

Create a `config.json` file (use `config.example.json` as template):

```json
{
  "whisper": {
    "model_size": "base",  // Options: tiny, base, small, medium, large
    "device": "auto",      // Options: cpu, cuda, auto
    "compute_type": "auto" // Options: int8, int16, float16, float32
  },
  "subtitle": {
    "chars_per_line": 42
  }
}
```

## Module Responsibilities

### `audio/extractor.py`
- Audio extraction from video files using FFmpeg
- Format validation and error handling
- Support for multiple video formats

### `transcription/whisper_transcriber.py`
- Speech-to-text transcription using faster-whisper
- Multi-language support
- GPU acceleration support

### `subtitle/generator.py`
- SRT subtitle file generation
- Text wrapping to maintain readability
- Time formatting (HH:MM:SS,mmm)

### `utils/logger.py`
- Centralized logging configuration
- Console and file logging
- Debug and info level support

### `utils/config.py`
- Configuration management with defaults
- File-based configuration loading
- Dot-notation access to settings

### `main.py`
- Main pipeline orchestration
- Video processing workflow
- Temporary file cleanup

## Model Size Comparison

| Model | Size | Speed | Accuracy |
|-------|------|-------|----------|
| tiny  | 39M  | Fastest | Lower |
| base  | 140M | Fast | Good |
| small | 244M | Medium | Better |
| medium| 769M | Slower | Very Good |
| large | 1550M| Slowest | Excellent |

## Troubleshooting

### FFmpeg not found
Ensure FFmpeg is installed and added to system PATH.

### Out of memory during transcription
- Use a smaller model size (e.g., "tiny" or "base")
- Set `device` to "cpu"

### Slow processing
- Use GPU if available (set `device` to "cuda")
- Use a smaller model

## Performance Tips

1. **GPU Acceleration**: Ensure CUDA is installed for faster GPU processing
2. **Model Selection**: Use "base" or "small" for good balance of speed/accuracy
3. **Batch Processing**: Process multiple videos in sequence to optimize resources

## License

MIT
