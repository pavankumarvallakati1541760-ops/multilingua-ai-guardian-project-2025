"""
Real ASR (Automatic Speech Recognition) using OpenAI Whisper.

We use lazy loading:
- The model is loaded only the first time we call transcribe_audio().
- This avoids long startup delays for the FastAPI server.
"""

from typing import Dict
import whisper

_model = None  # lazy-loaded model


def _get_model():
    """Load Whisper model only once (lazy)."""
    global _model
    if _model is None:
        # You can change "tiny" to "base" later if your PC is comfortable
        _model = whisper.load_model("tiny")
    return _model


def transcribe_audio_dummy(wav_path: str) -> Dict[str, str]:
    """
    Transcribe audio file using Whisper and return text + language code.

    We keep the old function name 'transcribe_audio_dummy'
    so that main.py does NOT need to change.
    """
    model = _get_model()
    result = model.transcribe(wav_path)
    text = (result.get("text") or "").strip()
    lang = result.get("language") or "en"

    return {"text": text, "language": lang}
