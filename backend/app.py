from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import soundfile as sf
import tempfile

from dsp import ensure_stereo, fir_eq, saturation, stereo_imager, clipper, lufs_normalize

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

@app.get('/')
def root():
    return {'status': 'online', 'engine': 'Ultimate Mastering AI'}

@app.post('/master')
async def master(file: UploadFile = File(...)):
    temp_input = tempfile.NamedTemporaryFile(delete=False, suffix='.wav')
    temp_output = tempfile.NamedTemporaryFile(delete=False, suffix='.wav')

    temp_input.write(await file.read())
    temp_input.close()

    audio, sr = sf.read(temp_input.name)

    audio = ensure_stereo(audio)
    audio = fir_eq(audio, sr)
    audio = saturation(audio)
    audio = stereo_imager(audio)
    audio = lufs_normalize(audio, sr)
    audio = clipper(audio)

    sf.write(temp_output.name, audio, sr)

    return FileResponse(temp_output.name, media_type='audio/wav', filename='mastered.wav')
