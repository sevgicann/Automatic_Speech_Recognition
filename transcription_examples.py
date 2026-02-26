"""
Examples of using the transcription module for audio transcription.
"""

from ai_subtitle_generator.transcription import (
    load_whisper_model,
    transcribe_audio,
    transcribe_batch,
    format_segments_as_text,
    get_transcription_stats
)


def example_1_basic_transcription():
    """Example 1: Basic transcription with auto-language detection"""
    print("\n" + "="*70)
    print("Example 1: Basic Transcription (Auto-detect language)")
    print("="*70)
    
    try:
        segments = transcribe_audio("audio.wav")
        
        print(f"\nFound {len(segments)} segments:\n")
        for start, end, text in segments:
            print(f"[{start:7.2f}s - {end:7.2f}s] {text}")
            
    except FileNotFoundError:
        print("Note: audio.wav not found. Skipping example.")
    except Exception as e:
        print(f"Error: {e}")


def example_2_turkish_transcription():
    """Example 2: Transcribe Turkish audio"""
    print("\n" + "="*70)
    print("Example 2: Turkish Language Transcription")
    print("="*70)
    
    try:
        # Transcribe Turkish audio
        segments = transcribe_audio(
            "turkish_audio.wav",
            language="tr",  # Turkish
            model_size="base"
        )
        
        print(f"\nTurkish transcription ({len(segments)} segments):\n")
        for start, end, text in segments:
            print(f"[{start:7.2f}s - {end:7.2f}s] {text}")
            
    except FileNotFoundError:
        print("Note: turkish_audio.wav not found. Skipping example.")
    except Exception as e:
        print(f"Error: {e}")


def example_3_translate_turkish_to_english():
    """Example 3: Translate Turkish audio to English"""
    print("\n" + "="*70)
    print("Example 3: Turkish to English Translation")
    print("="*70)
    
    try:
        # Translate Turkish to English
        segments = transcribe_audio(
            "turkish_audio.wav",
            language="tr",
            task="translate"  # Translate instead of transcribe
        )
        
        print(f"\nTranslation to English ({len(segments)} segments):\n")
        for start, end, text in segments:
            print(f"[{start:7.2f}s - {end:7.2f}s] {text}")
            
    except FileNotFoundError:
        print("Note: turkish_audio.wav not found. Skipping example.")
    except Exception as e:
        print(f"Error: {e}")


def example_4_reuse_model():
    """Example 4: Load model once and reuse for multiple transcriptions"""
    print("\n" + "="*70)
    print("Example 4: Model Reuse for Batch Processing")
    print("="*70)
    
    try:
        # Load model once (expensive operation)
        print("\nLoading model (this happens once)...")
        model = load_whisper_model(model_size="base")
        
        # Reuse model for multiple files
        audio_files = ["audio1.wav", "audio2.wav", "audio3.wav"]
        
        for audio_file in audio_files:
            try:
                print(f"\nTranscribing: {audio_file}")
                segments = transcribe_audio(
                    audio_file,
                    model=model,  # Reuse loaded model
                    language="tr"
                )
                print(f"  ✓ {len(segments)} segments")
            except FileNotFoundError:
                print(f"  ✗ File not found: {audio_file}")
            except Exception as e:
                print(f"  ✗ Error: {e}")
                
    except Exception as e:
        print(f"Error: {e}")


def example_5_batch_transcription():
    """Example 5: Batch transcription with error handling"""
    print("\n" + "="*70)
    print("Example 5: Batch Transcription")
    print("="*70)
    
    audio_files = [
        "meeting_english.wav",
        "interview_turkish.wav",
        "podcast_french.wav"
    ]
    
    try:
        results = transcribe_batch(
            audio_files,
            model_size="base",
            language="tr"  # All Turkish (or None for auto-detect)
        )
        
        print(f"\nBatch Results ({len(results)} files):\n")
        
        for audio_path, result in results.items():
            if isinstance(result, dict) and "error" in result:
                print(f"✗ {audio_path}: {result['error']}")
            else:
                segments = result
                print(f"✓ {audio_path}: {len(segments)} segments")
                
    except Exception as e:
        print(f"Error: {e}")


def example_6_format_and_statistics():
    """Example 6: Format output and calculate statistics"""
    print("\n" + "="*70)
    print("Example 6: Formatting and Statistics")
    print("="*70)
    
    try:
        segments = transcribe_audio("audio.wav", language="tr")
        
        # Get statistics
        stats = get_transcription_stats(segments)
        
        print("\nTranscription Statistics:")
        print(f"  Total segments: {stats['total_segments']}")
        print(f"  Total duration: {stats['total_duration']:.2f} seconds")
        print(f"  Total words: {stats['total_words']}")
        print(f"  Total characters: {stats['total_characters']}")
        print(f"  Avg segment duration: {stats['avg_segment_duration']:.2f}s")
        print(f"  Avg words per segment: {stats['avg_words_per_segment']:.1f}")
        
        # Format as text
        print("\nFormatted Output (with timestamps):")
        print("-" * 70)
        text = format_segments_as_text(segments, include_timestamps=True)
        print(text)
        print("-" * 70)
        
    except FileNotFoundError:
        print("Note: audio.wav not found. Skipping example.")
    except Exception as e:
        print(f"Error: {e}")


def example_7_custom_model_settings():
    """Example 7: Use custom model settings"""
    print("\n" + "="*70)
    print("Example 7: Custom Model Settings")
    print("="*70)
    
    try:
        segments = transcribe_audio(
            "audio.wav",
            model_size="small",      # Higher quality model
            language="tr",
            beam_size=10,            # Higher beam size = better quality
            best_of=10,              # More hypotheses
            temperature=0.0          # Deterministic (no randomness)
        )
        
        print(f"\nTranscription with custom settings:")
        print(f"  Model: small")
        print(f"  Language: Turkish")
        print(f"  Segments: {len(segments)}")
        
        # Show first few segments
        print(f"\nFirst segments:")
        for start, end, text in segments[:3]:
            print(f"[{start:7.2f}s] {text}")
            
    except FileNotFoundError:
        print("Note: audio.wav not found. Skipping example.")
    except Exception as e:
        print(f"Error: {e}")


def quick_reference():
    """Quick reference for common use cases"""
    print("\n" + "="*70)
    print("Quick Reference")
    print("="*70)
    
    print("""
# Load model
model = load_whisper_model("base")

# Auto-detect language
segments = transcribe_audio("audio.wav")

# Turkish language
segments = transcribe_audio("audio.wav", language="tr")

# Translate Turkish to English
segments = transcribe_audio("audio.wav", language="tr", task="translate")

# Batch process with reused model
results = transcribe_batch(["audio1.wav", "audio2.wav"], model=model)

# Get statistics
stats = get_transcription_stats(segments)

# Format output with timestamps
text = format_segments_as_text(segments, include_timestamps=True)

# Segment format: (start_time, end_time, text)
for start, end, text in segments:
    print(f"[{start:.2f}s - {end:.2f}s] {text}")
    """)


if __name__ == "__main__":
    print("\n" + "█"*70)
    print("█ AI SUBTITLE GENERATOR - TRANSCRIPTION EXAMPLES")
    print("█"*70)
    
    # Run examples
    example_1_basic_transcription()
    example_2_turkish_transcription()
    example_3_translate_turkish_to_english()
    example_4_reuse_model()
    example_5_batch_transcription()
    example_6_format_and_statistics()
    example_7_custom_model_settings()
    
    # Show quick reference
    quick_reference()
