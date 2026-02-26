#!/usr/bin/env python3
"""
Demo: Language Detection Features

This script demonstrates the automatic language detection capabilities
of the AI Subtitle Generator.
"""

import sys
from pathlib import Path


def demo_language_detection():
    """Demo language detection features"""
    
    print("\n" + "█" * 70)
    print("█ LANGUAGE DETECTION DEMO")
    print("█" * 70 + "\n")
    
    # Test imports
    print("1. Testing imports...")
    try:
        from ai_subtitle_generator.transcription import (
            detect_language,
            transcribe_audio,
            load_whisper_model
        )
        print("   ✓ All language detection imports successful\n")
    except ImportError as e:
        print(f"   ✗ Import failed: {e}")
        return False
    
    # Show available functions
    print("2. Available language detection functions:\n")
    print("   • detect_language(audio_path, model=None, model_size='base')")
    print("     └─ Detect language code and get probability scores")
    print()
    print("   • transcribe_audio(audio_path, language=None, ...)")
    print("     └─ Auto-detects language if not specified")
    print("     └─ Manual override possible with language parameter\n")
    
    # Show usage examples
    print("3. Usage examples:\n")
    
    examples = [
        ("Auto-detect language", """
lang, probs = detect_language("audio.wav")
print(f"Detected: {lang}")
print(f"Confidence: {probs[lang]:.1%}")"""),
        
        ("Transcribe with auto-detection", """
# Language automatically detected
segments = transcribe_audio("audio.wav")"""),
        
        ("Transcribe with manual override", """
# Skip auto-detection, use specified language
segments = transcribe_audio("audio.wav", language="tr")"""),
        
        ("Batch with language detection", """
model = load_whisper_model("base")
for audio_file in audio_files:
    lang, _ = detect_language(audio_file, model=model)
    segments = transcribe_audio(audio_file, model=model)
    print(f"{audio_file}: {lang}")"""),
    ]
    
    for title, code in examples:
        print(f"   {title}:")
        for line in code.strip().split('\n'):
            print(f"      {line}")
        print()
    
    # Show language codes
    print("4. Common language codes:\n")
    languages = {
        "en": "English",
        "tr": "Turkish",
        "es": "Spanish",
        "fr": "French",
        "de": "German",
        "it": "Italian",
        "pt": "Portuguese",
        "ru": "Russian",
        "zh": "Chinese",
        "ja": "Japanese",
        "ko": "Korean",
        "ar": "Arabic",
        "hi": "Hindi",
    }
    
    for code, name in languages.items():
        print(f"   {code:5} - {name}")
    print()
    print("   ... and 90+ more languages supported by Whisper\n")
    
    # Show workflow
    print("5. Language detection workflow:\n")
    print("""
    Transcribe without language parameter (RECOMMENDED):
    ┌────────────────────────────────────────────────────┐
    │ transcribe_audio("audio.wav")                       │
    ├────────────────────────────────────────────────────┤
    │ 1. Check if language specified → No                │
    │ 2. Auto-detect language from audio                 │
    │ 3. Log detected language with confidence           │
    │ 4. Use detected language for transcription         │
    │ 5. Return segments                                 │
    └────────────────────────────────────────────────────┘
    
    Transcribe with language parameter (MANUAL):
    ┌────────────────────────────────────────────────────┐
    │ transcribe_audio("audio.wav", language="tr")        │
    ├────────────────────────────────────────────────────┤
    │ 1. Check if language specified → Yes               │
    │ 2. Skip language detection                         │
    │ 3. Use specified language for transcription        │
    │ 4. Return segments                                 │
    └────────────────────────────────────────────────────┘
    """)
    
    # Show CLI usage
    print("6. CLI usage with language detection:\n")
    print("   # Auto-detect language:")
    print("   python -m ai_subtitle_generator.main video.mp4\n")
    print("   # Manual override (skips auto-detection):")
    print("   python -m ai_subtitle_generator.main video.mp4 -l tr\n")
    
    # Show benefits
    print("7. Benefits of language detection:\n")
    benefits = [
        "✓ No need to manually specify language",
        "✓ Works with mixed language content",
        "✓ Improves transcription accuracy",
        "✓ Provides confidence scores",
        "✓ Can override with manual language if needed",
        "✓ Faster with smaller models (still accurate)"
    ]
    
    for benefit in benefits:
        print(f"   {benefit}")
    print()
    
    # Show log output example
    print("8. Example log output:\n")
    log_example = """
   [14:23:45] Loading Whisper model: base (device: auto)
   [14:23:52] ✓ Model loaded
   [14:23:52] No language specified, auto-detecting...
   [14:23:58] ✓ Language auto-detected: tr (confidence: 98.5%)
   [14:23:58] Using auto-detected language: tr
   [14:23:58] Transcribing audio...
   [14:24:23] ✓ Transcription complete: 42 segments
    """
    
    for line in log_example.split('\n'):
        if line.strip():
            print(f"   {line}")
    print()
    
    # Summary
    print("█" * 70)
    print("█ NEXT STEPS")
    print("█" * 70 + "\n")
    print("""
1. Try language detection:
   python language_detection_examples.py

2. Process a video with auto-detection:
   python -m ai_subtitle_generator.main your_video.mp4

3. Check logs for detected language:
   tail -f ./logs/app.log

4. For detailed API:
   from ai_subtitle_generator.transcription import detect_language
   help(detect_language)
    """)
    
    print("█" * 70 + "\n")
    
    return True


if __name__ == "__main__":
    success = demo_language_detection()
    sys.exit(0 if success else 1)
