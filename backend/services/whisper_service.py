import os
from faster_whisper import WhisperModel
import tempfile

class WhisperService:
    def __init__(self):
        self.demo_mode = os.getenv("DEMO_MODE", "false").lower() == "true"
        if self.demo_mode:
            print("Whisper running in Demo mode (fast mock).")
            self.model = None
            return
            
        # Using base model for faster inference on CPU; can be changed for better accuracy
        model_size = "base"
        
        # Run on CPU with INT8 by default for widespread compatibility without GPU
        try:
            self.model = WhisperModel(model_size, device="cpu", compute_type="int8")
        except Exception as e:
            print(f"Error initializing WhisperModel: {e}")
            self.model = None

    def transcribe_audio(self, audio_bytes: bytes) -> str:
        if self.demo_mode:
            import time
            time.sleep(1)
            return "I lost my bike yesterday near the market."
            
        if self.model is None:
             return "Whisper model not initialized properly."
             
        # Save bytes to a temp file as whisper typically reads from file paths
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as temp_audio:
            temp_audio.write(audio_bytes)
            temp_audio_path = temp_audio.name
            
        try:
            segments, info = self.model.transcribe(temp_audio_path, beam_size=5)
            transcript = " ".join([segment.text for segment in segments])
            return transcript.strip()
        except Exception as e:
            print(f"Error during transcription: {e}")
            return ""
        finally:
            if os.path.exists(temp_audio_path):
                os.remove(temp_audio_path)

whisper_service = WhisperService()
