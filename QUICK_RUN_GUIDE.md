# Quick Reference: How to Run & Test

## 🚀 Quickest Way to Get Started

### Step 1: Prepare Your Video File
Get any video file in these formats:
- MP4, MKV, AVI, MOV, FLV, WMV, WEBM, M4V, 3GP

Example: `C:\Users\sevgi\Downloads\myvideo.mp4`

### Step 2: Run the Program

**Basic (Auto-detect language):**
```powershell
python -m ai_subtitle_generator.main "C:\path\to\your\video.mp4"
```

**Example:**
```powershell
python -m ai_subtitle_generator.main "D:\MyVideos\sample.mp4"
```

### Step 3: Check the Output
The program creates `sample.srt` in the same folder as your video.

Open it in any text editor to see the subtitles!

---

## 📝 Common Commands Cheat Sheet

| Need | Command |
|------|---------|
| **Auto-detect language** | `python -m ai_subtitle_generator.main "video.mp4"` |
| **Turkish audio** | `python -m ai_subtitle_generator.main "video.mp4" -l tr` |
| **English audio** | `python -m ai_subtitle_generator.main "video.mp4" -l en` |
| **Save to custom file** | `python -m ai_subtitle_generator.main "video.mp4" -o my_subs.srt` |
| **Faster (smaller model)** | `python -m ai_subtitle_generator.main "video.mp4" -m small` |
| **Better quality (larger model)** | `python -m ai_subtitle_generator.main "video.mp4" -m large` |
| **See detailed output** | `python -m ai_subtitle_generator.main "video.mp4" -v` |
| **See all options** | `python -m ai_subtitle_generator.main --help` |

---

## 🎯 Step-by-Step Example

Let's say you have a video at `D:\Videos\lecture.mp4`

### Windows PowerShell:
```powershell
cd C:\Users\sevgi\Downloads\VoiceProject

# Run the program
python -m ai_subtitle_generator.main "D:\Videos\lecture.mp4" -v

# OR if the file is in your current folder:
python -m ai_subtitle_generator.main "lecture.mp4" -v
```

### You'll see output like:
```
[1/4] Extracting audio from video...
✓ Audio extracted: audio.wav (500 MB)

[2/4] Detecting language...
✓ Language auto-detected: en (confidence: 95%)

[3/4] Transcribing audio...
✓ Transcription complete: 250 segments

[4/4] Generating SRT file...
✓ SRT file created: lecture.srt (450 KB)

✓ Done! Subtitles saved to: D:\Videos\lecture.srt
```

### Result:
A new file `lecture.srt` appears in `D:\Videos\`

---

## 🎬 Use the Generated SRT File

### With VLC Media Player:
1. Open VLC
2. Open your video file
3. Drag the `.srt` file into VLC window
4. Subtitles appear! 🎉

### With FFmpeg (Burn into Video):
```powershell
ffmpeg -i video.mp4 -vf subtitles=subtitle.srt output_with_subs.mp4
```

### With Any Video Editor:
Import the `.srt` file and add subtitles

---

## 🧪 Test Command Right Now

Change the path to your actual video file and run:

```powershell
python -m ai_subtitle_generator.main "C:\Users\sevgi\Downloads\YourVideoFile.mp4"
```

Replace `C:\Users\sevgi\Downloads\YourVideoFile.mp4` with your real file path!

---

## ✨ Advanced Options

### Test Different Languages

**Turkish:**
```powershell
python -m ai_subtitle_generator.main "video.mp4" -l tr
```

**Spanish:**
```powershell
python -m ai_subtitle_generator.main "video.mp4" -l es
```

**French:**
```powershell
python -m ai_subtitle_generator.main "video.mp4" -l fr
```

**Full list:** en, tr, es, fr, de, it, pt, ru, zh, ja, ko, ar, hi, auto

### Different Model Sizes

**Tiny (fastest, 40MB):**
```powershell
python -m ai_subtitle_generator.main "video.mp4" -m tiny
```

**Base (balanced, 140MB) - DEFAULT:**
```powershell
python -m ai_subtitle_generator.main "video.mp4" -m base
```

**Small (better quality, 240MB):**
```powershell
python -m ai_subtitle_generator.main "video.mp4" -m small
```

**Medium (high quality, 770MB):**
```powershell
python -m ai_subtitle_generator.main "video.mp4" -m medium
```

**Large (best quality, 3GB):**
```powershell
python -m ai_subtitle_generator.main "video.mp4" -m large
```

---

## 🐍 Use from Python Code

If you want to use the program in your own Python scripts:

```python
from ai_subtitle_generator.main import SubtitleGenerator

# Create generator
gen = SubtitleGenerator()

# Process video
srt_path = gen.process(
    video_path="your_video.mp4",
    language=None,  # Auto-detect
    model_size="base"
)

print(f"Subtitles saved to: {srt_path}")
```

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| "FFmpeg not found" | Install FFmpeg: https://ffmpeg.org/download.html |
| "File not found" | Use full path: `"C:\full\path\to\video.mp4"` |
| "Processing is slow" | Use smaller model: `-m tiny` or `-m small` |
| "Wrong language detected" | Specify manually: `-l tr` (or your language) |
| "Module not found" | Run: `pip install -r requirements.txt` |

---

## 📚 More Help

- **Full Guide:** `TESTING_GUIDE.md`
- **Project Info:** `README.md`
- **Language Detection:** `LANGUAGE_DETECTION.md`

---

**Ready? Pick your video and run:**
```
python -m ai_subtitle_generator.main "your_video.mp4"
```

That's it! 🎉
