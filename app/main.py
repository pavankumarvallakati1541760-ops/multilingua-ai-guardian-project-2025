from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pathlib import Path
import shutil
import uuid

from app.asr_whisper import transcribe_audio_dummy
from app.safety_filter import safety_check
from app.tts_out import tts_to_wav

# ---------- FOLDERS ----------

DATA_DIR = Path("data/audio_samples")
DATA_DIR.mkdir(parents=True, exist_ok=True)

# ---------- APP & CORS ----------

app = FastAPI(title="Multilingua AI Guardian - Mini Project")

# Allow our HTML/JS page to call the backend
origins = ["*"]   # in development we allow all origins

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- MODELS ----------

class PipelineResponse(BaseModel):
    transcript: str
    language: str
    safety_ok: bool
    safety_label: str
    tts_file: str   # filename inside data/audio_samples


# ---------- ENDPOINTS ----------

@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/pipeline", response_model=PipelineResponse)
async def pipeline(file: UploadFile = File(...)):
    """
    1) Accept audio file
    2) Save to disk
    3) Run dummy ASR
    4) Safety check
    5) Generate TTS reply
    6) Return JSON + TTS filename
    """

    # 1) Save file
    ext = Path(file.filename).suffix or ".wav"
    in_path = DATA_DIR / f"in_{uuid.uuid4().hex}{ext}"

    with in_path.open("wb") as f:
        shutil.copyfileobj(file.file, f)

    # 2) ASR (dummy for now)
    asr_result = transcribe_audio_dummy(str(in_path))
    transcript = asr_result["text"]
    language = asr_result["language"]

    # 3) Safety
    safety_ok, safety_label = safety_check(transcript, language)

    # 4) Decide reply text
    if safety_ok:
        reply_text = f"Command received. Transcript is: {transcript}"
    else:
        reply_text = (
            "Your request contained unsafe content and was blocked. "
            f"Reason: {safety_label}"
        )

    # 5) TTS
    out_path = DATA_DIR / f"out_{uuid.uuid4().hex}.wav"
    tts_to_wav(reply_text, str(out_path))

    # 6) Response
    return PipelineResponse(
        transcript=transcript,
        language=language,
        safety_ok=safety_ok,
        safety_label=safety_label,
        tts_file=out_path.name,
    )


@app.get("/tts/{fname}")
async def get_tts(fname: str):
    """
    Serve generated TTS audio by filename.
    """
    path = DATA_DIR / fname
    if not path.exists():
        return {"error": "file not found"}
    return FileResponse(path, media_type="audio/wav", filename=fname)
