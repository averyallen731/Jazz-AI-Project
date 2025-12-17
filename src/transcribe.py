import os
from basic_pitch.inference import predict_and_save

def transcribe_audio_to_midi(audio_path, output_dir):
    """
    Transcribes an audio file into MIDI using Basic Pitch.
    """
    os.makedirs(output_dir, exist_ok=True)
    predict_and_save([audio_path], output_dir)
    print(f"MIDI saved to {output_dir}")