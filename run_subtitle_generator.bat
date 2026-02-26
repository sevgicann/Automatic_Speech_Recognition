@echo off
REM Simple batch script to run the subtitle generator
REM Just drag a video file onto this file to process it

setlocal enabledelayedexpansion

REM Colors (Windows 10+)
for /F %%A in ('echo prompt $H ^| cmd') do set "BS=%%A"

REM Check if file was passed
if "%~1"=="" (
    echo.
    echo ================================================================================
    echo AI VIDEO SUBTITLE GENERATOR - Easy Batch Processor
    echo ================================================================================
    echo.
    echo USAGE:
    echo   Option 1: Drag a video file onto this script
    echo   Option 2: Run from command line:
    echo      run_subtitle_generator.bat "path\to\video.mp4" [language]
    echo.
    echo SUPPORTED VIDEO FORMATS:
    echo   MP4, MKV, AVI, MOV, FLV, WMV, WEBM, M4V, 3GP
    echo.
    echo EXAMPLES:
    echo   run_subtitle_generator.bat "video.mp4"
    echo   run_subtitle_generator.bat "video.mp4" tr
    echo   run_subtitle_generator.bat "video.mp4" en
    echo.
    echo LANGUAGE CODES:
    echo   en=English, tr=Turkish, es=Spanish, fr=French, de=German
    echo   it=Italian, pt=Portuguese, ru=Russian, zh=Chinese, ja=Japanese
    echo   ko=Korean, ar=Arabic, hi=Hindi, auto=Auto-detect
    echo.
    echo OUTPUT:
    echo   A subtitle file (*.srt) will be created in the same folder as the video
    echo.
    echo For more options, see: QUICK_RUN_GUIDE.md
    echo ================================================================================
    echo.
    pause
    exit /b 0
)

REM Get the video file path
set "VIDEO_FILE=%~1"
set "LANGUAGE=%~2"

REM Check if file exists
if not exist "!VIDEO_FILE!" (
    echo.
    echo ERROR: File not found: !VIDEO_FILE!
    echo.
    pause
    exit /b 1
)

REM Get the directory where this script is
set "SCRIPT_DIR=%~dp0"
cd /d "!SCRIPT_DIR!"

echo.
echo ================================================================================
echo AI VIDEO SUBTITLE GENERATOR
echo ================================================================================
echo.
echo Input Video: !VIDEO_FILE!
if "!LANGUAGE!"=="" (
    echo Language: Auto-detect
    echo.
    echo Processing... This may take several minutes depending on video length.
    echo.
    python -m ai_subtitle_generator.main "!VIDEO_FILE!" -v
) else (
    echo Language: !LANGUAGE!
    echo.
    echo Processing... This may take several minutes depending on video length.
    echo.
    python -m ai_subtitle_generator.main "!VIDEO_FILE!" -l !LANGUAGE! -v
)

REM Check if successful
if errorlevel 0 (
    echo.
    echo ================================================================================
    echo SUCCESS! 
    echo ================================================================================
    echo.
    echo Subtitle file generated in the same folder as your video.
    echo.
    echo Next steps:
    echo   1. Open VLC Media Player
    echo   2. Open your video file
    echo   3. Drag the .srt file onto the VLC window
    echo   4. Enjoy subtitles!
    echo.
) else (
    echo.
    echo ERROR: Processing failed!
    echo.
)

pause
exit /b %errorlevel%
