# 📁 Project File Structure & What Everything Does

## 🎯 Start Here!

**NEW USER?** Read these first (in order):
1. `START_HERE.md` ← **You are here!** 👈
2. `QUICK_RUN_GUIDE.md` - Quick reference for commands
3. `TESTING_GUIDE.md` - Detailed testing guide

---

## 🚀 To Run the Program

### Easiest Way (Windows):
```
Drag your video onto: run_subtitle_generator.bat
```

### Command Line:
```powershell
# make sure the Python interpreter is accessible from your shell (add it to %PATH% or reinstall
# with "Add Python to PATH" enabled).  If the `python` command still isn't found you can use
# the py launcher which is installed by default on Windows:
python -m ai_subtitle_generator.main "your_video.mp4"
# or equivalently:
py -m ai_subtitle_generator.main "your_video.mp4"
```

---

## 📂 Complete File Structure

```
VoiceProject/
│
├─ 📖 DOCUMENTATION FILES (Read These!)
│  ├─ START_HERE.md                    ← START HERE! Getting started guide
│  ├─ QUICK_RUN_GUIDE.md               ← Quick command reference
│  ├─ TESTING_GUIDE.md                 ← Detailed testing with examples
│  ├─ README.md                        ← Full project overview
│  ├─ ARCHITECTURE.md                  ← How the code works together
│  ├─ CLI_GUIDE.md                     ← Command-line options
│  ├─ QUICKSTART.md                    ← 5-minute quick start
│  └─ LANGUAGE_DETECTION.md            ← Language detection feature guide
│
├─ 🟢 EASY RUN SCRIPTS (Use These!)
│  ├─ run_subtitle_generator.bat       ← Drag & drop on Windows (EASIEST!)
│  ├─ quick_test.py                    ← Test if everything works
│  └─ validate_language_detection.py   ← Validate language detection
│
├─ 🐍 EXAMPLE SCRIPTS (Learn From These)
│  ├─ demo.py                          ← Feature demo
│  ├─ language_detection_demo.py       ← Language detection demo
│  ├─ language_detection_examples.py   ← 6 code examples
│  ├─ examples.py                      ← Audio extraction examples
│  ├─ transcription_examples.py        ← Transcription examples
│  ├─ srt_examples.py                  ← Subtitle generation examples
│  ├─ integrate_example.py             ← Full pipeline example
│  └─ test_language_detection.py       ← Language detection tests
│
├─ ⚙️ CONFIGURATION FILES
│  ├─ requirements.txt                 ← Python dependencies
│  ├─ config.example.json              ← Example configuration
│  └─ .gitignore                       ← Git ignore file
│
├─ 📦 CORE PACKAGE: ai_subtitle_generator/
│  │
│  ├─ main.py                          ← Entry point (use this!)
│  │
│  ├─ 🔊 Audio Processing
│  │  ├─ audio/
│  │  │  ├─ __init__.py
│  │  │  └─ extractor.py               ← Extract audio from video
│  │  │
│  │  └─ utils/
│  │     ├─ audio_utils.py             ← Main audio extraction functions
│  │     ├─ logger.py                  ← Logging setup
│  │     ├─ config.py                  ← Configuration management
│  │     └─ __init__.py
│  │
│  ├─ 🗣️ SPEECH-TO-TEXT
│  │  ├─ transcription/
│  │  │  ├─ __init__.py
│  │  │  ├─ transcribe_audio.py        ← Main transcription functions
│  │  │  │                             ← Includes: detect_language()
│  │  │  └─ whisper_transcriber.py     ← Whisper integration
│  │  
│  ├─ 📝 SUBTITLE GENERATION
│  │  ├─ subtitle/
│  │  │  ├─ __init__.py
│  │  │  ├─ generate_srt.py            ← SRT file generation
│  │  │  └─ generator.py               ← Legacy subtitle generator
│  │  
│  └─ __init__.py
│
├─ 📄 OUTPUT FILES (Created When You Run)
│  ├─ logs/
│  │  └─ app.log                       ← Detailed program logs
│  │
│  ├─ test_audio.wav                   ← Test audio file (created by quick_test)
│  ├─ test_output.srt                  ← Test subtitle file
│  └─ (Your video.srt)                 ← Your generated subtitles!
│
└─ 🔍 CACHE
   └─ ~/.cache/whisper/                ← Model cache (created auto)
```

---

## 📖 File Purposes

### 📚 Documentation (Read These!)

| File | Purpose |
|------|---------|
| `START_HERE.md` | Quick start guide - READ THIS FIRST! |
| `QUICK_RUN_GUIDE.md` | Command reference and examples |
| `TESTING_GUIDE.md` | Comprehensive testing guide |
| `README.md` | Full project documentation |
| `LANGUAGE_DETECTION.md` | Language detection feature details |
| `ARCHITECTURE.md` | How the code works together |
| `CLI_GUIDE.md` | Command-line interface reference |
| `QUICKSTART.md` | 5-minute quick start |

### ✨ Easy Run Scripts

| File | What It Does |
|------|-------------|
| `run_subtitle_generator.bat` | **Drag & drop your video here!** Works on Windows |
| `quick_test.py` | Check if everything is installed correctly |
| `validate_language_detection.py` | Validate language detection feature |

### 🐍 Example Scripts (Learn How to Use)

| File | Shows You How To |
|------|-----------------|
| `demo.py` | Test all features work |
| `language_detection_demo.py` | Use language detection |
| `language_detection_examples.py` | 6 real examples with code |
| `examples.py` | Extract audio from videos |
| `transcription_examples.py` | Transcribe audio to text |
| `srt_examples.py` | Generate subtitle files |
| `integrate_example.py` | Full pipeline end-to-end |

### ⚙️ Configuration

| File | Purpose |
|------|---------|
| `requirements.txt` | List of Python packages needed |
| `config.example.json` | Example of how to configure the program |
| `.gitignore` | Git ignore rules |

### 📦 Core Code (The Program)

| File | Does What |
|------|-----------|
| `ai_subtitle_generator/main.py` | Main entry point - runs everything |
| `ai_subtitle_generator/utils/audio_utils.py` | Extracts audio from video using FFmpeg |
| `ai_subtitle_generator/transcription/transcribe_audio.py` | Uses Whisper AI to transcribe (includes language detection!) |
| `ai_subtitle_generator/subtitle/generate_srt.py` | Creates .srt subtitle files |
| `ai_subtitle_generator/utils/logger.py` | Sets up logging to files |
| `ai_subtitle_generator/utils/config.py` | Manages configuration |

---

## 🎯 How Everything Works Together

```
Your Video File
      ↓
[1] Extract Audio (audio_utils.py)
      ↓
      audio.wav
      ↓
[2] Detect Language (transcribe_audio.py)
      ↓
      Language Code (en, tr, es, etc.)
      ↓
[3] Transcribe Audio (transcribe_audio.py + Whisper)
      ↓
      Segments with timestamps
      ↓
[4] Generate SRT (generate_srt.py)
      ↓
      subtitles.srt ← Your subtitles!
```

---

## 🚀 Quick Start (Pick One)

### Option 1: Windows Drag & Drop (EASIEST)
```
1. Find video file
2. Drag it onto: run_subtitle_generator.bat
3. Wait...
4. Get subtitles!
```

### Option 2: Command Line
```powershell
python -m ai_subtitle_generator.main "C:\path\to\video.mp4"
```

### Option 3: Python Code
```python
from ai_subtitle_generator.main import SubtitleGenerator
gen = SubtitleGenerator()
srt_path = gen.process("video.mp4")
```

---

## 💡 Tips & Tricks

**Test First:**
```powershell
python quick_test.py        # Verify everything works
```

**See What's Happening:**
```powershell
python -m ai_subtitle_generator.main "video.mp4" -v    # Verbose mode
```

**Faster Processing:**
```powershell
python -m ai_subtitle_generator.main "video.mp4" -m tiny    # Tiny model (fastest)
```

**Specify Language:**
```powershell
python -m ai_subtitle_generator.main "video.mp4" -l tr      # Turkish
```

**See All Options:**
```powershell
python -m ai_subtitle_generator.main --help
```

---

## 🧪 Testing Checklist

- [ ] Read `START_HERE.md`
- [ ] Run `python quick_test.py`
- [ ] Run with your first video: `python -m ai_subtitle_generator.main "video.mp4"`
- [ ] Check the generated `.srt` file
- [ ] Open in VLC with your video
- [ ] Enjoy your subtitles! 🎉

---

## 📊 Typical Processing Time

| Video Length | Tiny Model | Base Model | Large Model |
|--------------|-----------|-----------|-----------|
| 10 minutes   | ~2 min    | ~5 min    | ~15 min   |
| 1 hour       | ~12 min   | ~30 min   | ~90 min   |

*Times vary based on computer speed*

---

## ❓ What Do I Run?

**Beginner:** `run_subtitle_generator.bat` (just drag & drop)

**Simple:** 
```powershell
python -m ai_subtitle_generator.main "video.mp4"
```

**Learning:** Look at examples in `language_detection_examples.py`

**Advanced:** Use the API directly in your Python code

---

## 📞 Need Help?

1. Check `START_HERE.md` ← YOU ARE HERE
2. Read `QUICK_RUN_GUIDE.md` for commands
3. Read `TESTING_GUIDE.md` for detailed examples
4. Run `python -m ai_subtitle_generator.main --help`

---

## 🎬 Now Go Make Subtitles!

**Pick your video and run:**
```powershell
python -m ai_subtitle_generator.main "your_video.mp4"
```

**That's it! Subtitles coming right up!** 🚀✨
