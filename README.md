# Audio Splitter – Professional Audio Splitting Tool v1.1.0

Audio Splitter v1.1.0 is a professional desktop application designed to split audio files into smaller clips instantly. Ideal for podcasts, music tracks, lectures, or long recordings, it supports multiple formats and provides real-time progress feedback.

Built for musicians, content creators, audio engineers, and hobbyists, Audio Splitter emphasizes high performance, ease of use, and stability for efficiently splitting audio without data loss.

------------------------------------------------------------
WINDOWS DOWNLOAD (EXE)
------------------------------------------------------------

Download the latest Windows executable from GitHub Releases:

https://github.com/rogers-cyber/AudioSplitter/releases

- No Python installation required
- Standalone executable for Windows
- Ready-to-run out of the box
- Optimized for fast audio splitting

------------------------------------------------------------
DISTRIBUTION
------------------------------------------------------------

Audio Splitter is a paid/commercial desktop utility.

This repository/documentation may include:

- Production-ready Python source code
- Compiled desktop executables (Windows)
- Commercial licensing terms (see LICENSE / sales page)

Python is only required for running the source code version.

------------------------------------------------------------
FEATURES
------------------------------------------------------------

CORE CAPABILITIES

- 🔊 Split audio files into smaller clips instantly
- 🎛 Supports MP3, WAV, FLAC, OGG formats
- ⏹ Stop processing anytime safely
- ⚡ High-performance chunk-based splitting
- 📊 Real-time progress updates and logs
- 🗂 Auto filename with prefix and numbering
- 🧠 Handles large audio files efficiently

DURATION PRESETS

Audio Splitter provides quick presets:

- 10 minutes, 30 minutes, 1 hour, 2 hours
- Custom clip duration support

EXTENDED AUDIO SYSTEM

- Efficient splitting into target clip durations
- Smooth, real-time progress updates
- Handles very long audio efficiently
- Ensures no corrupted output during stop/cancel

USER INTERFACE

- Modern UI with ttkbootstrap
- Input/output selection panels
- Clip duration and filename prefix options
- Live preview of total audio duration and clips
- Scrollable logs and progress bar
- Start/Stop control buttons

------------------------------------------------------------
INSTALLATION (SOURCE CODE)
------------------------------------------------------------

1. Clone the repository:

git clone https://github.com/rogers-cyber/AudioSplitter.git
cd AudioSplitter

2. Install required dependencies:

pip install pydub ttkbootstrap

Ensure FFmpeg is installed and `ffmpeg.exe` / `ffprobe.exe` paths are correctly set in the script.

3. Run the application:

python AudioSplitter.py

------------------------------------------------------------
BUILD WINDOWS EXECUTABLE
------------------------------------------------------------

You can create a standalone Windows executable using PyInstaller.

1. Install PyInstaller:

pip install pyinstaller

2. Build the application:

pyinstaller --onefile --windowed --name "AudioSplitter" --icon=logo.ico AudioSplitter.py

The compiled executable will appear in:

dist/AudioSplitter.exe

------------------------------------------------------------
USAGE GUIDE
------------------------------------------------------------

1. Select Audio File  
Click "Browse" → choose your audio file (`.mp3`, `.wav`, `.flac`, `.ogg`).

2. Choose Output Folder  
Click "Browse" → select where the clips will be saved.

3. Configure Settings  
- Set clip duration (seconds)  
- Set filename prefix  

4. Start Splitting  
Click "Start" → monitor progress via progress bar and logs.

5. Stop Anytime  
Click "Stop" → safely cancels processing.

6. Preview  
Total duration and number of clips are displayed live.

------------------------------------------------------------
LOGGING & ERROR HANDLING
------------------------------------------------------------

Audio Splitter maintains real-time logs:  

- Displays progress and saved clips  
- Handles exceptions safely  
- Stops gracefully on user cancellation  
- Ensures no corrupted audio output  

------------------------------------------------------------
REPOSITORY STRUCTURE
------------------------------------------------------------

AudioSplitter/

├── AudioSplitter.py  
├── logo.ico  
├── README.md  
├── LICENSE  

Generated at runtime:

├── Split audio files (output folder)  

------------------------------------------------------------
DEPENDENCIES
------------------------------------------------------------

Python 3.10+

Libraries used:

- pydub  
- ttkbootstrap  
- tkinter  
- threading  
- math  
- os  
- sys  
- pathlib  

Ensure FFmpeg (`ffmpeg.exe` and `ffprobe.exe`) is installed for audio conversion.

------------------------------------------------------------
INTENDED USE
------------------------------------------------------------

Audio Splitter is ideal for:

- Splitting long audio into shorter clips  
- Preparing audio for podcasts or social media  
- Segmenting music tracks, lectures, or recordings  
- Efficient offline audio processing  

Optimized for stability, smooth performance, and offline usage.

------------------------------------------------------------
ABOUT
------------------------------------------------------------

Audio Splitter is developed by MateTools, focused on building professional offline productivity and creative tools for Windows users.

Website:

https://matetools.gumroad.com

© 2026 MateTools  
All rights reserved.

------------------------------------------------------------
LICENSE
------------------------------------------------------------

Audio Splitter is commercial software.

License terms:

- Distributed as commercial source code  
- Personal and commercial use allowed  
- Redistribution or resale as a competing product is prohibited  
- Rebranding or repackaging for resale is prohibited  
- Compiled executable usage allowed under commercial license  
- Modification for private internal use permitted  

For commercial licensing or enterprise deployment, contact the developer.
