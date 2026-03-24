import sys
from pathlib import Path
import os

# ================= FFMPEG FIX =================
FFMPEG_DIR = r"C:\ffmpeg\bin"
os.environ["PATH"] = FFMPEG_DIR + os.pathsep + os.environ.get("PATH", "")

from pydub import AudioSegment

import subprocess  # ADD THIS

# 🔥 ADD THIS BLOCK
_original_popen = subprocess.Popen
def silent_popen(*args, **kwargs):
    kwargs["creationflags"] = subprocess.CREATE_NO_WINDOW
    return _original_popen(*args, **kwargs)
subprocess.Popen = silent_popen

AudioSegment.converter = os.path.join(FFMPEG_DIR, "ffmpeg.exe")
AudioSegment.ffprobe = os.path.join(FFMPEG_DIR, "ffprobe.exe")

# ================= IMPORTS =================
import tkinter as tk
from tkinter import filedialog, messagebox
import ttkbootstrap as tb
from ttkbootstrap.widgets.scrolled import ScrolledText
import threading
import math

# ================= APP INFO =================
APP_NAME = "Audio Splitter"
APP_VERSION = "1.1.0"
APP_AUTHOR = "MateTools"
APP_WEBSITE = "https://matetools.gumroad.com"

# ================= RESOURCE =================
def resource_path(name):
    base = getattr(sys, "_MEIPASS", Path(__file__).parent)
    return Path(base) / name

# ================= APP =================
app = tk.Tk()
style = tb.Style(theme="superhero")

app.title(f"{APP_NAME} {APP_VERSION}")
app.geometry("950x600")

# Icon
try:
    app.iconbitmap(resource_path("logo.ico"))
except:
    pass

stop_event = threading.Event()

# ================= HELPERS =================
def ui(func, *args, **kwargs):
    app.after(0, lambda: func(*args, **kwargs))

def log_line(text):
    def _log():
        log.text.config(state="normal")
        log.text.insert("end", text + "\n")
        log.text.see("end")
        log.text.config(state="disabled")
    ui(_log)

# ================= MENU =================
def show_about():
    messagebox.showinfo(
        f"About {APP_NAME}",
        f"""
📌 {APP_NAME} v{APP_VERSION}

🔊 Professional Audio Splitting Tool
   - Split audio files into smaller clips instantly
   - Supports MP3, WAV, FLAC, OGG formats
   - Designed for speed and simplicity

⚡ Fast Processing
   - Efficient chunk-based splitting
   - Handles long audio files smoothly
   - Real-time progress updates

🎛 Flexible Output Options
   - Custom clip duration
   - Filename prefix control
   - Organized output folder structure

⏹ Stop Anytime
   - Safely stop processing without crashing
   - Keeps already exported clips

📊 Live Preview
   - Displays total duration
   - Calculates number of clips before processing

👨‍💻 Built by MateTools
   - Focused on performance and usability
   - Lightweight and fully offline

🌐 Website / Support
   - https://matetools.gumroad.com
"""
    )

def show_help():
    messagebox.showinfo(
        f"{APP_NAME} - User Guide",
        f"""
📘 {APP_NAME} - User Guide

1️⃣ Select Audio File
   - Click "Browse" to choose your audio file
   - Supported formats: MP3, WAV, FLAC, OGG

2️⃣ Choose Output Folder
   - Select where clips will be saved

3️⃣ Configure Settings
   - Set clip length (seconds)
   - Set filename prefix

4️⃣ Start Splitting
   - Click "Start"
   - Progress bar shows real-time progress
   - Logs display saved clips

5️⃣ Stop Anytime
   - Click "Stop" to safely cancel

💡 Tips
   - Use shorter clip lengths for social media content
   - Keep filenames organized with prefixes
   - Large files may take longer to process

⚠ Notes
   - Ensure FFmpeg is installed
   - Do not move/delete file during processing
"""
    )

menubar = tb.Menu(app)
file_menu = tb.Menu(menubar, tearoff=0)
file_menu.add_command(label="Exit", command=app.quit)

help_menu = tb.Menu(menubar, tearoff=0)
help_menu.add_command(label="User Guide", command=show_help)
help_menu.add_command(label="About", command=show_about)

menubar.add_cascade(label="File", menu=file_menu)
menubar.add_cascade(label="Help", menu=help_menu)

app.config(menu=menubar)

# ================= GUI =================
tb.Label(app, text=APP_NAME, font=("Segoe UI", 22, "bold")).pack(pady=(10, 2))

tb.Label(
    app,
    text="Fast offline audio splitter",
    font=("Segoe UI", 10, "italic"),
    foreground="#9ca3af"
).pack(pady=(0, 10))

# Input
input_card = tb.Labelframe(app, text="Audio Input", padding=15)
input_card.pack(fill="x", padx=10, pady=10)

audio_path = tk.StringVar()

tb.Entry(input_card, textvariable=audio_path).pack(side="left", fill="x", expand=True, padx=5)

def set_audio_path(path):
    audio_path.set(path)
    update_preview()

tb.Button(
    input_card,
    text="Browse",
    bootstyle="info",
    command=lambda: set_audio_path(
        filedialog.askopenfilename(filetypes=[("Audio", "*.mp3 *.wav *.flac *.ogg")])
    )
).pack(side="left", padx=5)

# Output
output_card = tb.Labelframe(app, text="Output Settings", padding=15)
output_card.pack(fill="x", padx=10, pady=10)

output_dir = tk.StringVar()

tb.Entry(output_card, textvariable=output_dir).pack(side="left", fill="x", expand=True, padx=5)

tb.Button(
    output_card,
    text="Browse",
    bootstyle="info",
    command=lambda: output_dir.set(filedialog.askdirectory())
).pack(side="left", padx=5)

file_prefix = tk.StringVar(value="audio")
tb.Label(output_card, text="Prefix:").pack(side="left", padx=5)
tb.Entry(output_card, textvariable=file_prefix, width=15).pack(side="left")

clip_length = tk.IntVar(value=10)
tb.Label(output_card, text="Seconds:").pack(side="left", padx=5)
tb.Entry(output_card, textvariable=clip_length, width=5).pack(side="left")

preview_label = tb.Label(output_card, text="Total: --s | Clips: --")
preview_label.pack(side="left", padx=10)

# Log
log_card = tb.Labelframe(app, text="Live Output", padding=15)
log_card.pack(fill="both", expand=True, padx=10, pady=10)

# Set a specific height (e.g., 10 lines)
log = ScrolledText(log_card, height=10)
log.pack(fill="both", expand=True)
log.text.config(state="disabled")

# Progress
progress = tb.Progressbar(app, maximum=100)
progress.pack(fill="x", padx=10, pady=5)

# ================= PREVIEW =================
def update_preview(*args):
    try:
        audio = AudioSegment.from_file(audio_path.get())
        duration = len(audio) / 1000
        clips = math.ceil(duration / clip_length.get())
        preview_label.config(text=f"Total: {duration:.2f}s | Clips: {clips}")
    except:
        preview_label.config(text="Total: --s | Clips: --")

clip_length.trace_add("write", lambda *args: update_preview())
audio_path.trace_add("write", lambda *args: update_preview())

# ================= SPLIT =================
def split_audio():
    if not audio_path.get() or not output_dir.get():
        messagebox.showerror("Error", "Select input and output")
        return

    stop_event.clear()
    ui(progress.configure, value=0)

    audio = AudioSegment.from_file(audio_path.get())
    total_ms = len(audio)
    step_ms = clip_length.get() * 1000
    total_clips = math.ceil(total_ms / step_ms)
    count = 0

    for i in range(0, total_ms, step_ms):
        if stop_event.is_set():
            log_line("⏹ Stopped by user")
            break

        chunk = audio[i:i+step_ms]
        filename = f"{file_prefix.get()}_{count:03d}.mp3"
        out_path = os.path.join(output_dir.get(), filename)

        # Export in small segments to update progress smoothly
        # Use export in-memory if needed, but here we'll simulate with small update steps
        chunk.export(out_path, format="mp3")

        count += 1
        # Smooth progress: update by percentage of total audio processed
        progress_value = min((i + step_ms) / total_ms * 100, 100)
        ui(progress.configure, value=progress_value)

        log_line(f"Saved: {filename}")

    ui(progress.configure, value=100)
    messagebox.showinfo("Done", f"Created {count} clips")

# ================= BUTTONS =================
bar = tb.Frame(app)
bar.pack(fill="x", padx=10, pady=5)

tb.Button(bar, text="Start", bootstyle="success",
          command=lambda: threading.Thread(target=split_audio, daemon=True).start()
).pack(side="left", padx=5)

tb.Button(bar, text="Stop", bootstyle="danger",
          command=lambda: stop_event.set()
).pack(side="left", padx=5)

# ================= START =================
app.mainloop()