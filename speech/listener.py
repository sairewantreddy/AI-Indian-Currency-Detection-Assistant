import torch
import sounddevice as sd
import numpy as np
import tempfile
import soundfile as sf
from faster_whisper import WhisperModel


class SpeechListener:


    def __init__(self):

        print("Loading Silero VAD...")

        self.vad_model, utils = torch.hub.load(
            repo_or_dir="snakers4/silero-vad",
            model="silero_vad",
            force_reload=False
        )


        (
            self.get_speech_timestamps,
            _,
            _,
            _,
            _
        ) = utils


        print("Loading Whisper...")

        self.whisper = WhisperModel(
            "base.en",
            device="cuda",
            compute_type="float16"
        )


        self.running = True



    def listen(self):

        audio = sd.rec(

            int(
                5 * 16000
            ),

            samplerate=16000,

            channels=1,

            dtype="float32"

        )


        sd.wait()


        audio = audio.flatten()



        speech = self.get_speech_timestamps(

            audio,

            self.vad_model,

            sampling_rate=16000

        )



        if len(speech) == 0:

            return "No Speech Detected"



        temp_path = "command.wav"



        sf.write(

            temp_path,

            audio,

            16000

        )



        segments, info = self.whisper.transcribe(

            temp_path,

            language="en"

        )



        text = ""


        for segment in segments:

            text += segment.text



        text = text.lower().strip()



        print(

            "You said:",

            text

        )


        return text