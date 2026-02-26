"""
Example usage of audio extraction utilities
"""

from ai_subtitle_generator.utils import extract_audio, extract_audio_batch


def example_single_extraction():
    """Extract audio from a single video file"""
    try:
        # Basic extraction
        audio = extract_audio("input.mp4")
        print(f"✓ Audio saved to: {audio}")
        
    except FileNotFoundError as e:
        print(f"✗ File not found: {e}")
    except ValueError as e:
        print(f"✗ Invalid format: {e}")
    except Exception as e:
        print(f"✗ Error: {e}")


def example_custom_output():
    """Extract audio with custom output path and format"""
    try:
        audio = extract_audio(
            video_path="movie.mp4",
            output_path="extracted_audio.mp3",
            audio_format="mp3"
        )
        print(f"✓ MP3 audio saved to: {audio}")
        
    except Exception as e:
        print(f"✗ Error: {e}")


def example_batch_extraction():
    """Extract audio from multiple videos"""
    videos = [
        "video1.mp4",
        "video2.mkv",
        "video3.avi"
    ]
    
    results = extract_audio_batch(
        video_paths=videos,
        output_dir="./audio_output",
        audio_format="wav"
    )
    
    # Check results
    for video, result in results.items():
        if isinstance(result, dict) and "error" in result:
            print(f"✗ {video}: {result['error']}")
        else:
            print(f"✓ {video} -> {result}")


def example_different_formats():
    """Extract audio in different formats"""
    formats = ["wav", "mp3", "aac", "flac"]
    
    for fmt in formats:
        try:
            audio = extract_audio(
                video_path="input.mp4",
                output_path=f"output.{fmt}",
                audio_format=fmt
            )
            print(f"✓ Extracted as {fmt.upper()}: {audio}")
        except Exception as e:
            print(f"✗ Failed to extract as {fmt.upper()}: {e}")


if __name__ == "__main__":
    print("Example 1: Single extraction")
    print("-" * 50)
    example_single_extraction()
    
    print("\n\nExample 2: Custom output")
    print("-" * 50)
    example_custom_output()
    
    print("\n\nExample 3: Batch extraction")
    print("-" * 50)
    example_batch_extraction()
    
    print("\n\nExample 4: Different formats")
    print("-" * 50)
    example_different_formats()
