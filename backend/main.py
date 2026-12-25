"""FastAPI entrypoint and API route stubs for CueScribe."""

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from backend.config import FRONTEND_DIR, settings
from backend.schemas import CourseProfileCreate

app = FastAPI(
    title="CueScribe API",
    description="Local-first lecture audio transcription & context-injected note workspace.",
    version="0.1.0",
)

if FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(FRONTEND_DIR)), name="static")


@app.get("/")
def serve_index():
    """Serve the zero-build web frontend."""
    index_file = FRONTEND_DIR / "index.html"
    if not index_file.exists():
        raise HTTPException(status_code=404, detail="Frontend index.html not found.")
    return FileResponse(index_file)


@app.get("/api/system/status")
def system_status():
    """Return local environment & configuration status."""
    return {
        "status": "scaffold",
        "version": "0.1.0",
        "asr_engine": settings.ASR_ENGINE,
        "whisper_model": settings.WHISPER_MODEL,
        "whisper_device": settings.WHISPER_DEVICE,
        "llm_configured": bool(settings.LLM_API_KEY),
    }


@app.get("/api/courses")
def list_courses():
    # TODO: Wire to storage.list_courses()
    raise HTTPException(status_code=501, detail="Not implemented yet.")


@app.post("/api/courses")
def create_course(payload: CourseProfileCreate):
    # TODO: Wire to storage.create_course(payload)
    raise HTTPException(status_code=501, detail="Not implemented yet.")


@app.post("/api/courses/{course_id}/extract-cues")
async def extract_cues(course_id: str, file: UploadFile = File(...)):
    # TODO: Parse uploaded PDF/PPTX -> extract ASR keywords & context -> merge into course glossary
    raise HTTPException(status_code=501, detail="Not implemented yet.")


@app.post("/api/sessions")
async def create_session(audio: UploadFile = File(...)):
    # TODO: Save audio, run local GPU ASR with course cues, generate notes via LLM API
    raise HTTPException(status_code=501, detail="Not implemented yet.")


@app.get("/api/sessions/{session_id}")
def get_session(session_id: str):
    # TODO: Return session metadata, timestamped transcript segments, and Markdown notes
    raise HTTPException(status_code=501, detail="Not implemented yet.")
