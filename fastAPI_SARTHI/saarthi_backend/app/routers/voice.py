from fastapi import APIRouter, UploadFile, File

router = APIRouter()

@router.post("/transcribe")
async def transcribe(file: UploadFile = File(...)):
    # Placeholder until a speech-to-text provider is selected.
    return {
        "filename": file.filename,
        "text": "Speech-to-text integration will be connected here."
    }

@router.post("/respond")
def voice_respond(text: str):
    # Placeholder until text-to-speech provider is selected.
    return {
        "text": text,
        "audio_status": "Text-to-speech integration will be connected here."
    }
