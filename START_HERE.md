# 🎬 MANUAL TESTING GUIDE - Start Here!

You asked "How do I run the program? I want to test manually with voice or video."

**Here are your 3 easiest options:**

---

## ✅ OPTION 1: Easiest Way (Windows Only)

### Use the Batch Script (Drag & Drop)

1. **Find a video file** on your computer
   - Example: `D:\Videos\my_video.mp4`, `C:\Downloads\sample.mp4`

2. **Drag the video file** onto this file:
   - `run_subtitle_generator.bat`
   
3. **Wait** for processing (takes a few minutes)

4. **Get your subtitles** - automatic `.srt` file created!

**That's it!** No command line needed. Just drag and drop. 🎉

---

## ✅ OPTION 2: Command Line (Windows PowerShell)

### Step 1: Open PowerShell
Press `Win + R`, type `powershell`, press Enter.

### Step 2: Go to Project Folder
```powershell
cd C:\Users\sevgi\Downloads\VoiceProject
```

### Step 3: Run with Your Video
```powershell
python -m ai_subtitle_generator.main "D:\Your\Video\File.mp4"
```

Replace `D:\Your\Video\File.mp4` with your actual video path!

### Step 4: Get Results
Done! Your file gets a `.srt` subtitle file created automatically.

---

## ✅ OPTION 3: Python Code (For Developers)

### Create a test script `test_my_video.py`:

```python
from ai_subtitle_generator.main import SubtitleGenerator

# Create the generator
gen = SubtitleGenerator()

# Process your video
srt_file = gen.process(
    video_path="path/to/your/video.mp4",
    language=None  # Auto-detect language
)

print(f"✓ Done! Subtitles saved to: {srt_file}")
```

### Run it:
```powershell
python test_my_video.py
```

---

## 🎯 Real-World Examples

### Example 1: English Video
```powershell
python -m ai_subtitle_generator.main "C:\Downloads\english_lecture.mp4"
```

### Example 2: Turkish Video (Manual language)
```powershell
python -m ai_subtitle_generator.main "C:\Downloads\turkish_movie.mp4" -l tr
```

### Example 3: Faster Processing (Small Model)
```powershell
python -m ai_subtitle_generator.main "C:\Downloads\video.mp4" -m small
```

### Example 4: See All Details (-v for verbose)
```powershell
python -m ai_subtitle_generator.main "C:\Downloads\video.mp4" -v
```

---

## 📊 What Happens When You Run It

1. **Extracts audio** from your video (creates `.wav` file)
2. **Detects the language** automatically (shows confidence %)
3. **Transcribes** the audio using AI
4. **Generates SRT file** with proper subtitle format
5. **Shows summary** of what was done

Example output:
```
[1/4] Extracting audio from video...
✓ Audio extracted: audio.wav (456 MB)

[2/4] Detecting language...
✓ Language auto-detected: en (confidence: 92%)

[3/4] Transcribing audio...
✓ Transcription complete: 120 segments

[4/4] Generating SRT file...
✓ SRT file created: video.srt (200 KB)

✓ Done! Subtitles saved to: video.srt
```

---

## 🎥 Use Subtitles with VLC Player

1. Open **VLC Media Player**
2. Open your video file
3. **Drag your `.srt` file** into VLC window
4. **See the subtitles!** 🎬

---

## 🧪 Test Without Your Own Video

Want to test first? Run the quick test:

```powershell
python quick_test.py
```

This creates a test file and shows you how everything works.

---

## 📝 Subtitle File Format (.srt)

Your generated file looks like this:

```
1
00:00:00,000 --> 00:00:02,500
Hello, welcome to the video

2
00:00:02,500 --> 00:00:05,000
Let's learn something new together

3
00:00:05,000 --> 00:00:08,000
This is really interesting!
```

You can:
- Open in text editor to edit
- Use in any video player
- Burn into video with FFmpeg
- Import to video editor

---

## 🚨 Troubleshooting Quick Fixes

| Error | Fix |
|-------|-----|
| "FFmpeg not found" | Install from https://ffmpeg.org/download.html |
| "File not found" | Use full path to video: `"C:\full\path\file.mp4"` |
| "Module not installed" | Run: `pip install -r requirements.txt` |
| "Slow processing" | Use: `-m tiny` or `-m small` for faster |
| "Wrong language" | Specify: `-l en` (en, tr, es, fr, de, etc.) |

---

## 🎯 Command Reference

```powershell
# Basic (auto-detect language)
python -m ai_subtitle_generator.main "video.mp4"

# Turkish
python -m ai_subtitle_generator.main "video.mp4" -l tr

# Fast processing
python -m ai_subtitle_generator.main "video.mp4" -m small

# Custom output file
python -m ai_subtitle_generator.main "video.mp4" -o my_subs.srt

# See all details
python -m ai_subtitle_generator.main "video.mp4" -v

# See all options
python -m ai_subtitle_generator.main --help
```

---

## 📚 More Documentation

- **QUICK_RUN_GUIDE.md** - Quick reference for all commands
- **TESTING_GUIDE.md** - Detailed testing with examples
- **README.md** - Full project overview
- **LANGUAGE_DETECTION.md** - Language detection details

---

## 🎬 Let's Get Started! 

### Choose your method:

**Option 1 (Easiest):** Drag video onto `run_subtitle_generator.bat` ✨

**Option 2 (Simple):** Copy-paste command:
```powershell
cd C:\Users\sevgi\Downloads\VoiceProject
python -m ai_subtitle_generator.main "your_video.mp4"
```

**Option 3 (Code):** Write Python script and run it

---

## ✅ NOW YOU'RE READY!

Pick any video file and start testing! 🎉

Any questions? Check the documentation files or run:
```powershell
python -m ai_subtitle_generator.main --help
```

---

**Happy subtitle generating!** 🎬✨
