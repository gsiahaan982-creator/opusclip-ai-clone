from fastapi import FastAPI, File, UploadFile
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import whisper
import moviepy.editor as mp
import os

app = FastAPI()

# Allow CORS supaya frontend bisa panggil API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pastikan folder untuk simpan file ada
os.makedirs("backend/uploads", exist_ok=True)
os.makedirs("backend/clips", exist_ok=True)

# Mount folder clips untuk akses video hasil potong
app.mount("/clips", StaticFiles(directory="backend/clips"), name="clips")

# Load model Whisper hanya sekali saat start server
model = whisper.load_model("base")

@app.post("/process/")
async def process_video(file: UploadFile = File(...)):
    file_location = f"backend/uploads/{file.filename}"
    with open(file_location, "wb") as f:
        f.write(await file.read())

    # Potong video 10 detik awal
    clip_path = f"backend/clips/clip_{file.filename}"
    clip = mp.VideoFileClip(file_location).subclip(0, 10)
    clip.write_videofile(clip_path, codec="libx264", audio_codec="aac")

    # Transkrip audio video clip dengan Whisper
    result = model.transcribe(clip_path)
    captions = result['text']

    # Hapus file upload asli (opsional)
    os.remove(file_location)

    return {
        "clip_url": f"/clips/clip_{file.filename}",
        "captions": captions
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
