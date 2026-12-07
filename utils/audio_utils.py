import os
from faster_whisper import WhisperModel
from moviepy import VideoFileClip
import tempfile

def extract_audio(video_path):

    fd, output_path = tempfile.mkstemp(suffix=".wav"); os.close(fd)
    clip = VideoFileClip(video_path)
    if clip.audio is None:
        clip.close()
        return None
    clip.audio.write_audiofile(output_path, codec="pcm_s16le", logger=None)
    clip.close()
    return output_path

_model = None
def _get_model(size):
    global _model
    if _model is None:
        _model = WhisperModel(size, device="cpu", compute_type="int8")
    return _model

def get_timestamped_transcript(audio_path, model_size="base"):

    model = _get_model(model_size)
    segments, _ = model.transcribe(audio_path, vad_filter=True, vad_parameters={"threshold": 0.5})

    return [
        {
            "start": round(seg.start, 2),
            "end": round(seg.end, 2),
            "text": seg.text.strip()
        }
        for seg in segments
    ]

def transcript_structure(segments):

    full_text=""

    for i in range(0, len(segments)-1, 2):
        
        question = segments[i]
        answer = segments[i+1]
        delay = round(answer['start'] - question['end'], 2)

        full_text += f"{question['text']}. {delay} seconds. {answer['text']}. "

    if len(segments) % 2 == 1:
        full_text += segments[-1]["text"]
    
    return full_text.strip()
