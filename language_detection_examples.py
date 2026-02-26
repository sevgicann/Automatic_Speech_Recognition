"""
Examples of using language detection features in the transcription module.
"""

from ai_subtitle_generator.transcription import (
    load_whisper_model,
    detect_language,
    transcribe_audio,
)


def example_1_language_detection():
    """Example 1: Explicitly detect language before transcription"""
    print("\n" + "="*70)
    print("Example 1: Language Detection")
    print("="*70)
    
    try:
        # Detect language from audio file
        language_code, probabilities = detect_language("audio.wav")
        
        print(f"\n✓ Detected Language: {language_code}")
        print(f"✓ Confidence: {probabilities.get(language_code, 0):.1%}")
        
        print("\nTop 3 languages by probability:")
        sorted_probs = sorted(probabilities.items(), key=lambda x: x[1], reverse=True)
        for lang, prob in sorted_probs[:3]:
            print(f"  {lang}: {prob:.1%}")
        
    except FileNotFoundError:
        print("Note: audio.wav not found. Skipping example.")
    except Exception as e:
        print(f"Error: {e}")


def example_2_auto_detect_transcription():
    """Example 2: Transcribe with automatic language detection"""
    print("\n" + "="*70)
    print("Example 2: Automatic Language Detection During Transcription")
    print("="*70)
    
    try:
        # Transcribe without specifying language (auto-detect)
        # Language will be detected automatically
        segments = transcribe_audio("audio.wav")
        
        print(f"\n✓ Transcription complete: {len(segments)} segments")
        print(f"✓ Language was auto-detected and used for transcription")
        
        # Show first few segments
        print("\nFirst 3 segments:")
        for i, (start, end, text) in enumerate(segments[:3], 1):
            print(f"{i}. [{start:.2f}s - {end:.2f}s] {text}")
        
    except FileNotFoundError:
        print("Note: audio.wav not found. Skipping example.")
    except Exception as e:
        print(f"Error: {e}")


def example_3_manual_override():
    """Example 3: Override auto-detection with manual language"""
    print("\n" + "="*70)
    print("Example 3: Manual Language Override")
    print("="*70)
    
    try:
        print("\nCase 1: Turkish audio with manual language specification")
        # Override auto-detection by specifying language explicitly
        segments = transcribe_audio("audio.wav", language="tr")
        
        print(f"✓ Used specified language: Turkish (tr)")
        print(f"✓ Segments: {len(segments)}")
        
    except FileNotFoundError:
        print("Note: audio.wav not found. Skipping example.")
    except Exception as e:
        print(f"Error: {e}")


def example_4_compare_detection_vs_manual():
    """Example 4: Compare auto-detection vs manual specification"""
    print("\n" + "="*70)
    print("Example 4: Compare Detection vs Manual Specification")
    print("="*70)
    
    try:
        # Load model once for efficiency
        model = load_whisper_model("base")
        
        print("\n1. Detecting language first...")
        detected_lang, probs = detect_language("audio.wav", model=model)
        print(f"   Detected: {detected_lang} ({probs.get(detected_lang, 0):.1%})")
        
        print("\n2. Transcribing with auto-detected language...")
        segments_auto = transcribe_audio("audio.wav", model=model)
        print(f"   Segments: {len(segments_auto)}")
        
        print("\n3. Transcribing with manual override (if different)...")
        # You could try a different language if needed
        segments_manual = transcribe_audio("audio.wav", model=model, language=detected_lang)
        print(f"   Segments: {len(segments_manual)}")
        
        print(f"\n✓ Both approaches recognized language: {detected_lang}")
        
    except FileNotFoundError:
        print("Note: audio.wav not found. Skipping example.")
    except Exception as e:
        print(f"Error: {e}")


def example_5_language_detection_with_probabilities():
    """Example 5: Analyze language detection probabilities"""
    print("\n" + "="*70)
    print("Example 5: Language Detection Probabilities")
    print("="*70)
    
    try:
        language, probabilities = detect_language("audio.wav")
        
        print(f"\nDetected language: {language}\n")
        print("Language probabilities:")
        print("-" * 70)
        
        # Sort by probability
        sorted_langs = sorted(
            probabilities.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        # Show top 10 languages
        for i, (lang, prob) in enumerate(sorted_langs[:10], 1):
            bar_length = int(prob * 50)
            bar = "█" * bar_length
            print(f"{lang:5} | {bar:<50} | {prob:6.2%}")
        
        print("-" * 70)
        
    except FileNotFoundError:
        print("Note: audio.wav not found. Skipping example.")
    except Exception as e:
        print(f"Error: {e}")


def example_6_batch_with_language_detection():
    """Example 6: Batch processing with language detection for each file"""
    print("\n" + "="*70)
    print("Example 6: Batch Processing with Language Detection")
    print("="*70)
    
    audio_files = ["audio1.wav", "audio2.wav", "audio3.wav"]
    
    try:
        # Load model once for efficiency
        model = load_whisper_model("base")
        
        print(f"\nProcessing {len(audio_files)} files with auto-language detection:\n")
        
        results = {}
        for audio_file in audio_files:
            try:
                # Detect language
                lang, _ = detect_language(audio_file, model=model)
                
                # Transcribe
                segments = transcribe_audio(audio_file, model=model)
                
                results[audio_file] = {
                    "language": lang,
                    "segments": len(segments)
                }
                
                print(f"✓ {audio_file}: {lang} ({len(segments)} segments)")
                
            except FileNotFoundError:
                print(f"✗ {audio_file}: Not found")
            except Exception as e:
                print(f"✗ {audio_file}: {e}")
        
        print("\nSummary:")
        for file, info in results.items():
            if "language" in info:
                print(f"  {file}: {info['language']}")
        
    except Exception as e:
        print(f"Error: {e}")


def quick_reference():
    """Quick reference for language detection features"""
    print("\n" + "="*70)
    print("Quick Reference: Language Detection")
    print("="*70)
    
    print("""
# Detect language explicitly
from ai_subtitle_generator.transcription import detect_language

language, probabilities = detect_language("audio.wav")
print(f"Detected: {language}")
print(f"Probabilities: {probabilities}")


# Transcribe with auto-detection (default)
from ai_subtitle_generator.transcription import transcribe_audio

segments = transcribe_audio("audio.wav")
# Language is automatically detected and used


# Transcribe with manual language (override auto-detection)
segments = transcribe_audio("audio.wav", language="tr")
# Forces Turkish language, skips auto-detection


# Auto-detect with reusable model
from ai_subtitle_generator.transcription import load_whisper_model

model = load_whisper_model("base")
lang1, _ = detect_language("file1.wav", model=model)
lang2, _ = detect_language("file2.wav", model=model)
# Reuses model for efficiency


# Batch processing with language detection
from ai_subtitle_generator.transcription import transcribe_audio, load_whisper_model

model = load_whisper_model("base")
for audio_file in audio_files:
    segments = transcribe_audio(audio_file, model=model)
    # Each file gets its own language auto-detection
    """)


if __name__ == "__main__":
    print("\n" + "█"*70)
    print("█ LANGUAGE DETECTION EXAMPLES")
    print("█"*70)
    
    # Run examples
    example_1_language_detection()
    example_2_auto_detect_transcription()
    example_3_manual_override()
    example_4_compare_detection_vs_manual()
    example_5_language_detection_with_probabilities()
    example_6_batch_with_language_detection()
    
    # Show quick reference
    quick_reference()
    
    print("\n" + "█"*70)
    print("█ Examples completed!")
    print("█"*70 + "\n")
