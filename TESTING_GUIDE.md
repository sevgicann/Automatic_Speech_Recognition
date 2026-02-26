# Testing Guide: AI Video Subtitle Generator

This guide shows you how to test the subtitle generator with your own video and audio files.

## Prerequisites

Make sure you have installed:
1. **FFmpeg** - Required for audio extraction
2. **Python dependencies** - Install with: `pip install -r requirements.txt`

### Check FFmpeg Installation

```powershell
ffmpeg -version
```

If FFmpeg is not installed, download from: https://ffmpeg.org/download.html

### Install Python Dependencies

```powershell
pip install -r requirements.txt
```

---

## Quick Start: Full Video Processing

### 1. Basic Usage (Auto-detect Language)

```powershell
python -m ai_subtitle_generator.main your_video.mp4
```

This will:
- ✓ Extract audio from video
- ✓ Auto-detect language
- ✓ Transcribe using Whisper
- ✓ Generate `your_video.srt`

**Output file:** `your_video.srt` (same directory as video)

### 2. Specify Output Location

```powershell
python -m ai_subtitle_generator.main your_video.mp4 -o subtitles.srt
```

### 3. Specify Language (Skip Auto-detection)

```powershell
python -m ai_subtitle_generator.main your_video.mp4 -l tr
```

Supported languages:
- `en` - English
- `tr` - Turkish
- `es` - Spanish
- `fr` - French
- `de` - German
- `it` - Italian
- `pt` - Portuguese
- `ru` - Russian
- `zh` - Chinese
- `ja` - Japanese
- `ko` - Korean
- `ar` - Arabic
- `hi` - Hindi
- `auto` - Auto-detect (default)

### 4. Use Smaller/Larger Model

```powershell
# Faster but less accurate (tiny model - 40MB)
python -m ai_subtitle_generator.main your_video.mp4 -m tiny

# High accuracy but slower (large model - 3GB)
python -m ai_subtitle_generator.main your_video.mp4 -m large
```

Model sizes: `tiny`, `base`, `small`, `medium`, `large`

### 5. Verbose Output (See Details)

```powershell
python -m ai_subtitle_generator.main your_video.mp4 -v
```

Shows detailed progress and detected language confidence.

### 6. View Help

```powershell
python -m ai_subtitle_generator.main --help
```

---

## Advanced: Test Individual Components

### Option A: Test Language Detection Only

```powershell
python language_detection_examples.py
```

Or write your own test:

```python
from ai_subtitle_generator.transcription import detect_language

# Test with your audio file
lang, confidence = detect_language("path/to/audio.wav")
print(f"Detected language: {lang}")
print(f"Confidence: {confidence}")
```

### Option B: Extract Audio from Video

```powershell
# Interactive example
python -c "
from ai_subtitle_generator.utils.audio_utils import extract_audio

audio_path = extract_audio('your_video.mp4', output_path='extracted_audio.wav')
print(f'Audio extracted to: {audio_path}')
"
```

### Option C: Transcribe Audio Only

```powershell
# With auto-detection
python -c "
from ai_subtitle_generator.transcription import transcribe_audio

segments = transcribe_audio('your_audio.wav')
for start, end, text in segments:
    print(f'[{start:.2f}s - {end:.2f}s] {text}')
"
```

### Option D: Generate SRT from Existing Segments

```python
from ai_subtitle_generator.subtitle.generate_srt import create_srt_file

segments = [
    (0.0, 2.5, "Hello, this is a test"),
    (2.5, 5.0, "This is the second subtitle"),
    (5.0, 8.0, "And this is the third one")
]

srt_path = create_srt_file(segments, "output.srt")
print(f"SRT file created: {srt_path}")
```

---

## Step-by-Step Manual Testing

### Step 1: Prepare Video File

Get a video file in one of these formats:
- MP4, MKV, AVI, MOV, FLV, WMV, WEBM, M4V, 3GP

Example: `C:\Users\sevgi\Downloads\sample_video.mp4`

### Step 2: Run Basic Test with Verbose Mode

```powershell
cd C:\Users\sevgi\Downloads\VoiceProject
python -m ai_subtitle_generator.main "C:\path\to\your\video.mp4" -v
```

You'll see output like:
```
[1/4] Extracting audio from video...
✓ Audio extracted: audio.wav (456 MB)

[2/4] Detecting language...
✓ Language auto-detected: en (confidence: 87%)

[3/4] Transcribing audio...
✓ Transcription complete: 125 segments

[4/4] Generating SRT file...
✓ SRT file created: video.srt (245 KB)

✓ Done! Subtitles saved to: video.srt
```

### Step 3: View Generated SRT File

Open the `.srt` file in a text editor:

```
1
00:00:00,000 --> 00:00:02,500
Hello, this is the first subtitle

2
00:00:02,500 --> 00:00:05,000
This is the second subtitle

3
00:00:05,000 --> 00:00:08,000
And this is the third one
```

### Step 4: Use SRT with Video Player

Use the SRT file with:
- **VLC Media Player** - Rename to same as video, put in same folder
- **FFmpeg** - Burn subtitles into video
- **Video Editors** - Import the SRT file

---

## Example Videos for Testing

### Option 1: Use an Existing Video
If you have a video file, use it directly:
```powershell
python -m ai_subtitle_generator.main "D:\Videos\MyVideo.mp4"
```

### Option 2: Create a Test Video with FFmpeg

Create a 10-second video with text speaking:

```powershell
# This requires FFmpeg and a TTS tool, skip if not available
# Simpler: just use an existing video or audio file
```

### Option 3: Test with Audio Files Only

If you don't have video, use audio directly:

```powershell
# Extract audio from any video first
python -c "
from ai_subtitle_generator.utils.audio_utils import extract_audio
extract_audio('input_video.mp4', 'test_audio.wav')
"

# Then test transcription
python -c "
from ai_subtitle_generator.transcription import transcribe_audio
segments = transcribe_audio('test_audio.wav')
for s, e, t in segments:
    print(f'[{s:.1f}s] {t}')
"
```

---

## Testing Workflow for Different Languages

### Test Turkish Audio
```powershell
python -m ai_subtitle_generator.main "turkish_video.mp4" -l tr
```

### Test English Audio with Auto-detection
```powershell
python -m ai_subtitle_generator.main "english_video.mp4"
```

### Compare Auto-detection vs Manual
```powershell
# Auto-detect
python -m ai_subtitle_generator.main "video.mp4" -v

# Manual Turkish
python -m ai_subtitle_generator.main "video.mp4" -l tr -v

# Check if they match
```

---

## Demo Scripts

Run the provided demo scripts to see everything work:

### 1. Language Detection Demo
```powershell
python language_detection_demo.py
```

Shows all language detection capabilities.

### 2. Language Detection Examples
```powershell
python language_detection_examples.py
```

6 practical examples with expected output.

### 3. Validation Suite
```powershell
python validate_language_detection.py
```

Verify all features are installed correctly.

---

## Troubleshooting

### Error: "FFmpeg not found"
**Solution:** Install FFmpeg from https://ffmpeg.org/download.html

### Error: "No module named 'faster_whisper'"
**Solution:** 
```powershell
pip install faster-whisper
```

### Error: "File not found"
**Solution:** Use full path to video file:
```powershell
python -m ai_subtitle_generator.main "C:\full\path\to\video.mp4"
```

### Video Processing is Slow
**Solution:** Use smaller model:
```powershell
python -m ai_subtitle_generator.main "video.mp4" -m small
```

### Wrong Language Detected
**Solution:** Specify language manually:
```powershell
python -m ai_subtitle_generator.main "video.mp4" -l tr
```

---

## Next Steps

1. ✓ Test with your video file
2. ✓ Check the generated SRT file
3. ✓ Use SRT with your video player
4. ✓ Try different languages and models
5. ✓ Integrate into your workflow

---

## API Usage (Python)

Use the subtitle generator programmatically:

```python
from ai_subtitle_generator.main import SubtitleGenerator

# Create generator
gen = SubtitleGenerator()

# Process video
srt_path = gen.process(
    video_path="video.mp4",
    output_srt="subtitles.srt",
    language=None,  # Auto-detect
    model_size="base"
)

print(f"Subtitles saved to: {srt_path}")
```

---

## Command Reference

| Task | Command |
|------|---------|
| Full pipeline | `python -m ai_subtitle_generator.main video.mp4` |
| With custom output | `python -m ai_subtitle_generator.main video.mp4 -o subs.srt` |
| Specific language | `python -m ai_subtitle_generator.main video.mp4 -l tr` |
| Faster processing | `python -m ai_subtitle_generator.main video.mp4 -m small` |
| Verbose output | `python -m ai_subtitle_generator.main video.mp4 -v` |
| Help | `python -m ai_subtitle_generator.main --help` |

---

**Ready to test?** Pick a video file and run the program! 🎬
