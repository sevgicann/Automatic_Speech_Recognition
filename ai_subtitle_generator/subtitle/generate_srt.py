"""
SRT subtitle file generation utilities.

This module provides clean, reusable functions for converting transcription 
segments into properly formatted .srt subtitle files.
"""

from pathlib import Path
from typing import List, Tuple, Optional
from ..utils.logger import get_logger

logger = get_logger(__name__)


# Type alias
Segment = Tuple[float, float, str]  # (start_time, end_time, text)


def format_timestamp(seconds: float) -> str:
    """
    Convert seconds to SRT time format (HH:MM:SS,mmm).
    
    SRT uses commas for milliseconds, not periods.
    
    Args:
        seconds: Time in seconds (float).
    
    Returns:
        str: Timestamp in SRT format "HH:MM:SS,mmm"
    
    Examples:
        >>> format_timestamp(0.0)
        '00:00:00,000'
        >>> format_timestamp(5.5)
        '00:00:05,500'
        >>> format_timestamp(125.234)
        '00:02:05,234'
        >>> format_timestamp(3665.999)
        '01:01:05,999'
    """
    # Calculate time components
    hours = int(seconds // 3600)
    remaining = seconds - (hours * 3600)
    
    minutes = int(remaining // 60)
    secs = remaining - (minutes * 60)
    
    # Extract whole seconds and milliseconds
    whole_secs = int(secs)
    millis = int((secs - whole_secs) * 1000)
    
    # Ensure milliseconds don't exceed 999 due to rounding
    if millis >= 1000:
        millis = 999
    
    return f"{hours:02d}:{minutes:02d}:{whole_secs:02d},{millis:03d}"


def wrap_text(text: str, chars_per_line: int = 42) -> str:
    """
    Wrap text to specified character width for better readability.
    
    Breaks text at word boundaries to avoid splitting words.
    
    Args:
        text: Text to wrap.
        chars_per_line: Maximum characters per line (default: 42).
    
    Returns:
        str: Text with line breaks.
    
    Examples:
        >>> text = "This is a very long subtitle that should be wrapped"
        >>> print(wrap_text(text, 20))
        This is a very long
        subtitle that should
        be wrapped
    """
    if len(text) <= chars_per_line:
        return text
    
    words = text.split()
    lines = []
    current_line = []
    current_length = 0
    
    for word in words:
        word_length = len(word)
        
        # Check if adding this word exceeds the limit
        if current_length + word_length + len(current_line) > chars_per_line:
            if current_line:
                lines.append(" ".join(current_line))
                current_line = [word]
                current_length = word_length
            else:
                # Word itself is longer than limit, add it anyway
                lines.append(word)
                current_length = 0
        else:
            current_line.append(word)
            current_length += word_length
    
    if current_line:
        lines.append(" ".join(current_line))
    
    return "\n".join(lines)


def merge_segments(
    segments: List[Segment],
    max_duration: float = 5.0,
    max_chars: int = 100
) -> List[Segment]:
    """
    Optionally merge nearby segments to create longer subtitles.
    
    Useful for combining very short segments while keeping text readable.
    
    Args:
        segments: List of (start_time, end_time, text) tuples.
        max_duration: Maximum duration per merged segment (seconds).
        max_chars: Maximum characters per merged segment.
    
    Returns:
        List of merged segments.
    
    Examples:
        >>> segments = [(0, 1, "Hi"), (1, 2, "there")]
        >>> merged = merge_segments(segments)
        >>> merged[0]  # Merged into one segment
        (0, 2, 'Hi there')
    """
    if not segments:
        return []
    
    merged = []
    current_start, current_end, current_text = segments[0]
    
    for start, end, text in segments[1:]:
        duration = current_end - current_start
        combined_text = f"{current_text} {text}"
        
        # Check if we can merge this segment
        can_merge = (
            duration < max_duration and
            len(combined_text) < max_chars and
            end - current_start < max_duration
        )
        
        if can_merge:
            # Merge segments
            current_end = end
            current_text = combined_text
        else:
            # Save current segment and start new one
            merged.append((current_start, current_end, current_text))
            current_start = start
            current_end = end
            current_text = text
    
    # Add last segment
    merged.append((current_start, current_end, current_text))
    
    return merged


def create_srt_file(
    segments: List[Segment],
    output_path: str,
    wrap_text_at: Optional[int] = 42,
    merge: bool = False,
    merge_max_duration: float = 5.0,
    encoding: str = "utf-8"
) -> str:
    """
    Create a properly formatted SRT subtitle file from transcription segments.
    
    This is the main function to convert Whisper segments into an SRT file.
    The SRT format consists of:
    1. Sequential number
    2. Start --> End time stamps
    3. Subtitle text
    4. Blank line
    
    Args:
        segments: List of (start_time, end_time, text) tuples.
                 Times should be in seconds (float).
        output_path: Path to save the SRT file (e.g., "subtitles.srt").
        wrap_text_at: Character limit per line (set to None to disable wrapping).
                     Default: 42 characters (recommended for readability).
        merge: Merge short segments for better readability (default: False).
        merge_max_duration: Max duration for merged segments (default: 5.0s).
        encoding: File encoding (default: "utf-8").
    
    Returns:
        str: Absolute path to created SRT file.
    
    Raises:
        ValueError: If segments list is empty.
        IOError: If file cannot be written.
    
    Examples:
        >>> segments = [
        ...     (0.0, 2.5, "Hello world"),
        ...     (2.5, 5.0, "This is a test")
        ... ]
        >>> srt_path = create_srt_file(segments, "output.srt")
        >>> print(srt_path)
        '/path/to/output.srt'
    """
    if not segments:
        raise ValueError("Segments list cannot be empty")
    
    output_path = Path(output_path)
    
    # Create output directory if needed
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    logger.info(f"Creating SRT file: {output_path}")
    logger.debug(f"Segments to process: {len(segments)}")
    
    # Optionally merge segments
    if merge:
        logger.info(f"Merging segments (max_duration: {merge_max_duration}s)")
        segments = merge_segments(segments, max_duration=merge_max_duration)
        logger.info(f"Merged to {len(segments)} segments")
    
    # Write SRT file
    try:
        with open(output_path, "w", encoding=encoding) as f:
            for index, (start, end, text) in enumerate(segments, 1):
                # 1. Subtitle number
                f.write(f"{index}\n")
                
                # 2. Time range
                start_ts = format_timestamp(start)
                end_ts = format_timestamp(end)
                f.write(f"{start_ts} --> {end_ts}\n")
                
                # 3. Text (optionally wrapped)
                if wrap_text_at:
                    text = wrap_text(text, wrap_text_at)
                
                f.write(f"{text}\n")
                
                # 4. Blank line (except after last subtitle)
                if index < len(segments):
                    f.write("\n")
        
        # Verify file was created
        if not output_path.exists():
            raise IOError(f"Failed to create output file: {output_path}")
        
        file_size = output_path.stat().st_size
        logger.info(
            f"SRT file created successfully: {output_path} "
            f"({file_size:,} bytes)"
        )
        
        return str(output_path.resolve())
    
    except IOError as e:
        logger.error(f"Failed to write SRT file: {e}")
        raise
    except Exception as e:
        logger.error(f"Error creating SRT file: {e}")
        raise


def read_srt_file(srt_path: str) -> List[Segment]:
    """
    Read and parse an existing SRT file.
    
    Useful for reading previously generated SRT files back into segment format.
    
    Args:
        srt_path: Path to SRT file to read.
    
    Returns:
        List of (start_time, end_time, text) tuples.
    
    Raises:
        FileNotFoundError: If SRT file doesn't exist.
        ValueError: If SRT format is invalid.
    
    Examples:
        >>> segments = read_srt_file("subtitles.srt")
        >>> for start, end, text in segments:
        ...     print(f"[{start:.2f}s] {text}")
    """
    srt_path = Path(srt_path)
    
    if not srt_path.exists():
        raise FileNotFoundError(f"SRT file not found: {srt_path}")
    
    segments = []
    
    try:
        with open(srt_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
        
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            
            # Skip empty lines and comments
            if not line:
                i += 1
                continue
            
            # Check if this is a subtitle number
            if not line.isdigit():
                i += 1
                continue
            
            # Next line should be timestamp
            i += 1
            if i >= len(lines):
                break
            
            timestamp_line = lines[i].strip()
            if " --> " not in timestamp_line:
                continue
            
            # Parse timestamps
            try:
                start_str, end_str = timestamp_line.split(" --> ")
                start = _parse_srt_timestamp(start_str.strip())
                end = _parse_srt_timestamp(end_str.strip())
            except ValueError:
                logger.warning(f"Invalid timestamp: {timestamp_line}")
                i += 1
                continue
            
            # Collect text lines until blank line
            i += 1
            text_lines = []
            while i < len(lines):
                text_line = lines[i].rstrip()
                if not text_line.strip():
                    break
                text_lines.append(text_line)
                i += 1
            
            text = " ".join(text_lines)
            segments.append((start, end, text))
            i += 1
        
        logger.info(f"Read {len(segments)} segments from: {srt_path}")
        return segments
    
    except Exception as e:
        logger.error(f"Failed to read SRT file: {e}")
        raise


def _parse_srt_timestamp(timestamp_str: str) -> float:
    """
    Parse SRT timestamp (HH:MM:SS,mmm) to seconds.
    
    Args:
        timestamp_str: Timestamp string in format "HH:MM:SS,mmm"
    
    Returns:
        float: Time in seconds
    
    Raises:
        ValueError: If timestamp format is invalid
    """
    try:
        # Replace comma with period for parsing milliseconds
        timestamp_str = timestamp_str.replace(",", ".")
        
        # Split by colons
        parts = timestamp_str.split(":")
        if len(parts) != 3:
            raise ValueError(f"Invalid timestamp format: {timestamp_str}")
        
        hours = int(parts[0])
        minutes = int(parts[1])
        seconds = float(parts[2])
        
        total_seconds = hours * 3600 + minutes * 60 + seconds
        return total_seconds
    
    except (ValueError, IndexError) as e:
        raise ValueError(f"Cannot parse timestamp: {timestamp_str}") from e


def validate_srt_file(srt_path: str) -> dict:
    """
    Validate an SRT file and return statistics.
    
    Args:
        srt_path: Path to SRT file.
    
    Returns:
        dict: Validation report with statistics.
    
    Examples:
        >>> report = validate_srt_file("subtitles.srt")
        >>> print(f"Valid: {report['is_valid']}")
        >>> print(f"Segments: {report['segment_count']}")
    """
    try:
        segments = read_srt_file(srt_path)
        
        total_duration = segments[-1][1] if segments else 0
        total_chars = sum(len(text) for _, _, text in segments)
        total_words = sum(len(text.split()) for _, _, text in segments)
        
        # Check for gaps or overlaps
        issues = []
        for i in range(len(segments) - 1):
            current_end = segments[i][1]
            next_start = segments[i + 1][0]
            
            if current_end > next_start:
                issues.append(f"Overlap between segment {i+1} and {i+2}")
            elif next_start - current_end > 1.0:
                issues.append(f"Large gap between segment {i+1} and {i+2}")
        
        return {
            "is_valid": len(issues) == 0,
            "segment_count": len(segments),
            "total_duration": total_duration,
            "total_characters": total_chars,
            "total_words": total_words,
            "issues": issues
        }
    
    except Exception as e:
        return {
            "is_valid": False,
            "error": str(e)
        }


if __name__ == "__main__":
    # Example usage
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python generate_srt.py <json_segments_file> <output_srt>")
        print("Or: python generate_srt.py --test")
        print("\nExample:")
        print("  python generate_srt.py segments.json output.srt")
        sys.exit(1)
    
    if sys.argv[1] == "--test":
        # Test with sample segments
        test_segments = [
            (0.0, 2.5, "Hello, welcome to this video"),
            (2.5, 5.0, "This is a test of the SRT generator"),
            (5.0, 8.5, "The quick brown fox jumps over the lazy dog"),
            (8.5, 11.0, "SRT files are great for subtitles"),
            (11.0, 13.5, "They support proper timing"),
        ]
        
        print("Testing SRT generation...")
        output = create_srt_file(test_segments, "test_output.srt")
        print(f"✓ Created: {output}\n")
        
        # Read it back
        print("Reading back the file...")
        segments = read_srt_file(output)
        for start, end, text in segments:
            print(f"[{start:.2f}s - {end:.2f}s] {text}")
        
        # Validate
        print("\nValidating...")
        report = validate_srt_file(output)
        print(f"Valid: {report['is_valid']}")
        print(f"Segments: {report['segment_count']}")
        print(f"Duration: {report['total_duration']:.2f}s")
        
    else:
        # Load segments from JSON and create SRT
        import json
        
        segments_file = sys.argv[1]
        output_file = sys.argv[2] if len(sys.argv) > 2 else "output.srt"
        
        try:
            with open(segments_file) as f:
                data = json.load(f)
                segments = [tuple(s) for s in data]
            
            srt_path = create_srt_file(segments, output_file)
            print(f"✓ SRT file created: {srt_path}")
            
        except FileNotFoundError:
            print(f"✗ File not found: {segments_file}")
            sys.exit(1)
        except Exception as e:
            print(f"✗ Error: {e}")
            sys.exit(1)
