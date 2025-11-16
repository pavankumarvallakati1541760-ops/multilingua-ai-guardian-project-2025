"""
Simple Text-to-Speech wrapper using pyttsx3.

Given some text and an output path, it generates a WAV file.
"""

import pyttsx3
from pathlib import Path

_engine = pyttsx3.init()

def tts_to_wav(text: str, out_path: str) -> str:
    """
    Convert text to speech and save it as a WAV file.

    Args:
        text: text to speak
        out_path: full path to output WAV file

    Returns:
        The same out_path (for convenience)
    """
    out_file = Path(out_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)

    _engine.save_to_file(text, str(out_file))
    _engine.runAndWait()

    return str(out_file)
