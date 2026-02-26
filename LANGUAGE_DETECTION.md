# Language Detection Feature

Automatic language detection for transcription using OpenAI's Whisper model.

## Overview

The AI Subtitle Generator automatically detects the language of audio files. This means you don't need to specify the language manually - the system will identify it and use the correct language for transcription.

## Features

✅ **Automatic Detection** - Auto-detects language from audio
✅ **Manual Override** - Specify language to skip auto-detection
✅ **Confidence Scores** - Get probability for all detected languages
✅ **Multi-language** - Supports 99+ languages
✅ **Accurate** - Uses Whisper's language detection
✅ **Efficient** - Detection reuses loaded model

## How It Works

### Default Behavior (Auto-Detect)

```python
from ai_subtitle_generator.transcription import transcribe_audio

# Language automatically detected
segments = transcribe_audio("audio.wav")
```

**Process:**
1. Check if language parameter is provided
2. If not → Auto-detect language from audio
3. Log detected language with confidence score
4. Use detected language for transcription
5. Return segments

### Manual Override

```python
# Skip auto-detection, use specified language
segments = transcribe_audio("audio.wav", language="tr")
```

**Process:**
1. Check if language parameter is provided
2. If yes → Use specified language (skip detection)
3. Transcribe using specified language
4. Return segments

## API Functions

### detect_language()

Explicitly detect language from audio file:

```python
from ai_subtitle_generator.transcription import detect_language

language_code, probabilities = detect_language("audio.wav")

print(f"Detected: {language_code}")
print(f"Turkish probability: {probabilities.get('tr', 0):.1%}")
print(f"English probability: {probabilities.get('en', 0):.1%}")
```

**Returns:**
- `language_code`: 2-letter language code (e.g., "tr", "en")
- `probabilities`: Dict of all detected languages with confidence scores

### transcribe_audio()

Transcribe with automatic language detection (default):

```python
from ai_subtitle_generator.transcription import transcribe_audio

# Auto-detects language
segments = transcribe_audio("audio.wav")

# Manual override
segments = transcribe_audio("audio.wav", language="tr")
```

**Parameters:**
- `audio_path`: Path to audio file
- `model`: Optional pre-loaded WhisperModel
- `language`: Optional language code (None = auto-detect)
- `model_size`: "tiny", "base", "small", "medium", "large"
- `task`: "transcribe" or "translate"

## CLI Usage

### Auto-Detect (Recommended)

```bash
# Language auto-detected
python -m ai_subtitle_generator.main video.mp4
```

**Output if auto-detect enabled:**
```
[14:23:52] No language specified, auto-detecting...
[14:23:58] ✓ Language auto-detected: tr (confidence: 98.5%)
[14:23:58] Using auto-detected language: tr
```

### Manual Override

```bash
# Skip auto-detection, force Turkish
python -m ai_subtitle_generator.main video.mp4 -l tr
```

## Supported Languages

Whisper supports 99+ languages including:

Common languages:
- **en** - English
- **tr** - Turkish
- **es** - Spanish
- **fr** - French
- **de** - German
- **it** - Italian
- **pt** - Portuguese
- **ru** - Russian
- **zh** - Chinese (Simplified)
- **ja** - Japanese
- **ko** - Korean
- **ar** - Arabic
- **hi** - Hindi

Plus many more! See Whisper's [supported languages](https://github.com/openai/whisper/blob/main/whisper/tokenizer.py).

## Examples

### Example 1: Basic Auto-Detection

```python
from ai_subtitle_generator.transcription import transcribe_audio

# Transcribe with auto language detection
segments = transcribe_audio("turkish_video.wav")

# Segments are transcribed in Turkish automatically
```

**Logs:**
```
No language specified, auto-detecting...
✓ Language auto-detected: tr (confidence: 98.5%)
Transcription complete. Segments: 50, Final Language: tr
```

### Example 2: Get Language Probabilities

```python
from ai_subtitle_generator.transcription import detect_language

language, probs = detect_language("audio.wav")

print(f"Detected: {language}")
for lang, prob in sorted(probs.items(), key=lambda x: x[1], reverse=True)[:3]:
    print(f"  {lang}: {prob:.1%}")
```

**Output:**
```
Detected: tr
  tr: 98.5%
  en: 1.2%
  ar: 0.3%
```

### Example 3: Manual Override

```python
from ai_subtitle_generator.transcription import transcribe_audio

# Use manual language (skip auto-detection)
segments = transcribe_audio("audio.wav", language="en")
```

**Logs:**
```
Using specified language: en
Transcribing audio...
Transcription complete. Segments: 25, Final Language: en
```

### Example 4: Batch Processing

```python
from ai_subtitle_generator.transcription import transcribe_audio, load_whisper_model

# Load model once
model = load_whisper_model("base")

# Process multiple files
for audio_file in ["file1.wav", "file2.wav", "file3.wav"]:
    # Each file gets its own language detection
    segments = transcribe_audio(audio_file, model=model)
```

### Example 5: Language Detection Pipeline

```python
from ai_subtitle_generator.transcription import detect_language, transcribe_audio

audio_file = "unknown_language.wav"

# Step 1: Detect language
lang, probs = detect_language(audio_file)
print(f"Detected language: {lang}")

# Step 2: Transcribe
segments = transcribe_audio(audio_file, language=lang)

# Step 3: Process results
for start, end, text in segments:
    print(f"[{start:.2f}s - {end:.2f}s] {text}")
```

## Performance Tips

### For Better Accuracy

1. **Use larger models** for edge cases
   ```bash
   python -m ai_subtitle_generator.main video.mp4 -m large
   ```

2. **Provide language hint** if detection uncertain
   ```python
   segments = transcribe_audio("audio.wav", language="tr")
   ```

3. **Good audio quality** improves detection
   - Clear speech
   - Minimal background noise
   - Appropriate volume

### For Speed

1. **Auto-detection overhead is minimal**
   - Detection happens before transcription
   - Uses same model
   - Typically < 10 seconds

2. **Batch processing efficiency**
   - Load model once
   - Process multiple files
   - Reuse model for all files

## Troubleshooting

### Detection Accuracy Issues

**Problem:** Language detected incorrectly

**Solutions:**
1. Check audio quality
2. Provide language override: `language="tr"`
3. Use larger model: `-m large`
4. Check logs for confidence score

### Performance Issues

**Problem:** Detection is slow

**Solutions:**
1. Use smaller model: `-m tiny`
2. Batch process with reused model
3. Process shorter audio segments

## Configuration

No configuration needed! Language detection works out of the box.

Optional: Override defaults in `config.json`:

```json
{
  "whisper": {
    "language": null,          // null = auto-detect
    "model_size": "base",      // Model for detection
    "device": "auto"           // auto = GPU if available
  }
}
```

## Implementation Details

### Language Detection Process

1. **Pre-transcription check**
   - If language parameter provided → Use it
   - If language parameter None → Auto-detect

2. **Auto-detection**
   - Run Whisper transcription with language=None
   - Whisper analyzes audio and detects language
   - Extract language code from transcription info
   - Get confidence/probability scores

3. **Transcription**
   - Use detected language for final transcription
   - Apply specified parameters (beam size, etc.)
   - Return segments

4. **Logging**
   - Log detected language with confidence
   - Log language source (detected/manual)
   - Log any detection errors

### Detection Confidence

Whisper provides confidence scores for all detected languages:

```python
language, probabilities = detect_language("audio.wav")

# probabilities is dict of language_code -> confidence (0.0-1.0)
confidence = probabilities.get(language, 0)
print(f"Confidence: {confidence:.1%}")
```

**Interpretation:**
- 90%+ : Very confident
- 70-90%: Confident
- 50-70%: Moderate confidence
- <50%: Low confidence (consider override)

## Language Code Reference

See [Whisper language support](https://github.com/openai/whisper/blob/main/whisper/tokenizer.py) for complete list.

Common codes:
```
af - Afrikaans
ar - Arabic
en - English
es - Spanish
fr - French
de - German
hi - Hindi
it - Italian
ja - Japanese
ko - Korean
pt - Portuguese
ru - Russian
tr - Turkish
zh - Chinese
```

## FAQ

**Q: Will language detection slow down processing?**
A: No, minimal overhead (<10 seconds). Detection reuses the same model.

**Q: What if I don't want auto-detection?**
A: Provide language parameter: `language="en"` skips detection.

**Q: Can detection handle mixed language audio?**
A: Detects primary language. For mixed languages, may need manual override.

**Q: How accurate is detection?**
A: Very accurate (>95%) for clear audio. Confidence scores provided.

**Q: Does it detect regional variants?**
A: Detects base language (e.g., "es" for all Spanish variants).

**Q: Is internet required?**
A: No, detection works entirely offline.

## See Also

- [README.md](README.md) - Main documentation
- [ARCHITECTURE.md](ARCHITECTURE.md) - Technical details
- [language_detection_examples.py](language_detection_examples.py) - Code examples
- [language_detection_demo.py](language_detection_demo.py) - Feature demo
