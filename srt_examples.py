"""
Examples of using the SRT subtitle generation functions.
"""

from ai_subtitle_generator.subtitle import (
    create_srt_file,
    read_srt_file,
    format_timestamp,
    wrap_text,
    merge_segments,
    validate_srt_file
)


# Sample transcription segments
SAMPLE_SEGMENTS = [
    (0.0, 2.5, "Hello, welcome to this video about AI and subtitle generation."),
    (2.5, 5.0, "Today we're going to learn how to automatically generate subtitles."),
    (5.0, 8.5, "The quick brown fox jumps over the lazy dog in the subtitle generator test."),
    (8.5, 11.0, "SRT files are the standard format for video subtitles."),
    (11.0, 13.5, "They contain timing information and text for each subtitle."),
    (13.5, 16.0, "This makes them perfect for video editing software."),
    (16.0, 18.5, "Let's create one now using our subtitle generator."),
    (18.5, 21.0, "It's easy and automated with our Python module."),
]


def example_1_basic_srt_creation():
    """Example 1: Create a basic SRT file from segments"""
    print("\n" + "="*70)
    print("Example 1: Basic SRT File Creation")
    print("="*70)
    
    try:
        # Create SRT file
        output_path = create_srt_file(
            SAMPLE_SEGMENTS,
            "output1.srt"
        )
        
        print(f"\n✓ SRT file created: {output_path}\n")
        
        # Show content
        with open(output_path, 'r') as f:
            print("File content (first 500 chars):")
            print("-" * 70)
            content = f.read()
            print(content[:500])
            if len(content) > 500:
                print("...")
            print("-" * 70)
        
    except Exception as e:
        print(f"✗ Error: {e}")


def example_2_without_text_wrapping():
    """Example 2: Create SRT without text wrapping"""
    print("\n" + "="*70)
    print("Example 2: SRT Without Text Wrapping")
    print("="*70)
    
    try:
        output_path = create_srt_file(
            SAMPLE_SEGMENTS,
            "output2.srt",
            wrap_text_at=None  # Disable text wrapping
        )
        
        print(f"\n✓ Created without wrapping: {output_path}")
        
        # Show first few lines
        with open(output_path, 'r') as f:
            lines = f.readlines()
            print("\nFirst 10 lines:")
            for line in lines[:10]:
                print(line.rstrip())
        
    except Exception as e:
        print(f"✗ Error: {e}")


def example_3_with_merged_segments():
    """Example 3: Create SRT with segment merging"""
    print("\n" + "="*70)
    print("Example 3: SRT with Merged Segments")
    print("="*70)
    
    # Create short segments to demonstrate merging
    short_segments = [
        (0.0, 0.5, "Hello"),
        (0.5, 1.0, "world"),
        (1.0, 1.5, "this"),
        (1.5, 2.0, "is"),
        (2.0, 2.5, "a"),
        (2.5, 3.0, "test"),
        (5.0, 7.0, "After a gap, longer text appears here."),
    ]
    
    try:
        output_path = create_srt_file(
            short_segments,
            "output3.srt",
            merge=True,
            merge_max_duration=3.0
        )
        
        print(f"\n✓ Original segments: {len(short_segments)}")
        print(f"✓ Created (after merging): {output_path}")
        
        # Display merged result
        segments = read_srt_file(output_path)
        print(f"✓ Final segments: {len(segments)}\n")
        
        for i, (start, end, text) in enumerate(segments, 1):
            print(f"{i}. [{start:.2f}s - {end:.2f}s] {text}")
        
    except Exception as e:
        print(f"✗ Error: {e}")


def example_4_timestamp_formatting():
    """Example 4: Demonstrate timestamp formatting"""
    print("\n" + "="*70)
    print("Example 4: Timestamp Formatting")
    print("="*70)
    
    test_times = [
        0.0,
        1.5,
        5.234,
        60.0,      # 1 minute
        125.5,     # 2:05.5
        3661.999,  # 1 hour, 1 minute, 1.999 seconds
    ]
    
    print("\nSeconds → SRT Format:\n")
    for seconds in test_times:
        formatted = format_timestamp(seconds)
        print(f"  {seconds:10.3f}s → {formatted}")


def example_5_text_wrapping():
    """Example 5: Demonstrate text wrapping"""
    print("\n" + "="*70)
    print("Example 5: Text Wrapping")
    print("="*70)
    
    long_text = "The quick brown fox jumps over the lazy dog multiple times in this very long subtitle that needs to be wrapped properly."
    
    print(f"\nOriginal text ({len(long_text)} chars):")
    print(f"  {long_text}\n")
    
    for limit in [40, 50, 60]:
        wrapped = wrap_text(long_text, limit)
        print(f"Wrapped at {limit} chars:")
        for line in wrapped.split('\n'):
            print(f"  {line}")
        print()


def example_6_reading_existing_srt():
    """Example 6: Read and parse existing SRT file"""
    print("\n" + "="*70)
    print("Example 6: Reading Existing SRT File")
    print("="*70)
    
    try:
        # First create an SRT file
        output_path = create_srt_file(SAMPLE_SEGMENTS, "temp_read.srt")
        
        # Now read it back
        segments = read_srt_file(output_path)
        
        print(f"\n✓ Read {len(segments)} segments from: {output_path}\n")
        
        for i, (start, end, text) in enumerate(segments, 1):
            duration = end - start
            print(f"{i}. [{start:7.2f}s - {end:7.2f}s] ({duration:5.2f}s) {text[:50]}...")
        
    except Exception as e:
        print(f"✗ Error: {e}")


def example_7_validate_srt():
    """Example 7: Validate SRT file"""
    print("\n" + "="*70)
    print("Example 7: SRT File Validation")
    print("="*70)
    
    try:
        # Create an SRT file
        output_path = create_srt_file(SAMPLE_SEGMENTS, "temp_validate.srt")
        
        # Validate it
        report = validate_srt_file(output_path)
        
        print(f"\nValidation Results:")
        print(f"  Valid: {report['is_valid']}")
        print(f"  Segments: {report['segment_count']}")
        print(f"  Total duration: {report['total_duration']:.2f}s")
        print(f"  Total words: {report['total_words']}")
        print(f"  Total characters: {report['total_characters']}")
        
        if report['issues']:
            print(f"\n  Issues found:")
            for issue in report['issues']:
                print(f"    - {issue}")
        else:
            print(f"\n  ✓ No issues found!")
        
    except Exception as e:
        print(f"✗ Error: {e}")


def example_8_complete_workflow():
    """Example 8: Complete workflow from segments to SRT"""
    print("\n" + "="*70)
    print("Example 8: Complete Workflow")
    print("="*70)
    
    # Simulate transcription segments from Whisper
    whisper_segments = [
        (0.0, 3.0, "Welcome to the AI subtitle generator demonstration."),
        (3.0, 6.0, "This tool automatically converts speech to subtitles."),
        (6.0, 9.5, "It uses OpenAI's Whisper model for accurate transcription."),
        (9.5, 13.0, "The output is a standard SRT subtitle file."),
        (13.0, 16.0, "You can use this with any video player or editor."),
    ]
    
    try:
        # Step 1: Create SRT from segments
        srt_path = create_srt_file(
            whisper_segments,
            "complete_workflow.srt",
            wrap_text_at=50
        )
        print(f"\n✓ Step 1: Created SRT file: {srt_path}")
        
        # Step 2: Read it back
        segments = read_srt_file(srt_path)
        print(f"✓ Step 2: Read {len(segments)} segments")
        
        # Step 3: Display statistics
        report = validate_srt_file(srt_path)
        print(f"✓ Step 3: Validation report:")
        print(f"    - Duration: {report['total_duration']:.2f}s")
        print(f"    - Words: {report['total_words']}")
        print(f"    - Valid: {report['is_valid']}")
        
        # Step 4: Show preview
        print(f"\n✓ Step 4: Preview (first 2 subtitles):")
        print("-" * 70)
        with open(srt_path, 'r') as f:
            lines = f.readlines()
            # Find the blank line after second subtitle
            blank_count = 0
            for i, line in enumerate(lines):
                print(line.rstrip())
                if not line.strip():
                    blank_count += 1
                    if blank_count >= 2:
                        break
        print("-" * 70)
        
    except Exception as e:
        print(f"✗ Error: {e}")


def quick_reference():
    """Quick reference for common use cases"""
    print("\n" + "="*70)
    print("Quick Reference")
    print("="*70)
    
    print("""
# Create SRT from segments
srt_file = create_srt_file(segments, "output.srt")

# With text wrapping disabled
srt_file = create_srt_file(segments, output.srt", wrap_text_at=None)

# With segment merging
srt_file = create_srt_file(segments, "output.srt", merge=True)

# Read existing SRT
segments = read_srt_file("subtitles.srt")

# Format time
timestamp = format_timestamp(125.5)  # Returns "00:02:05,500"

# Wrap text
wrapped = wrap_text("Long text here...", chars_per_line=42)

# Validate SRT
report = validate_srt_file("subtitles.srt")

# Segment format
segments are list of tuples: (start_time, end_time, text)
start_time and end_time are floats (seconds)
    """)


if __name__ == "__main__":
    print("\n" + "█"*70)
    print("█ AI SUBTITLE GENERATOR - SRT GENERATION EXAMPLES")
    print("█"*70)
    
    # Run examples
    example_1_basic_srt_creation()
    example_2_without_text_wrapping()
    example_3_with_merged_segments()
    example_4_timestamp_formatting()
    example_5_text_wrapping()
    example_6_reading_existing_srt()
    example_7_validate_srt()
    example_8_complete_workflow()
    
    # Show quick reference
    quick_reference()
    
    print("\n" + "█"*70)
    print("█ Examples completed!")
    print("█"*70 + "\n")
