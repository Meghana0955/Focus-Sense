# utils/alerts.py
import os
import platform

def beep():
    if platform.system() == "Darwin":  # macOS
        os.system("afplay /System/Library/Sounds/Ping.aiff")
    else:
        print("\a")

def warning_text(count):
    return f"⚠️ WARNING: Head moved {count} times"
