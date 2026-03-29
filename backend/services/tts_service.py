import tempfile
import edge_tts
import asyncio
import base64
import os

class TTSService:
    def __init__(self):
        # Default voices using edge-tts
        self.en_voice = "en-IN-NeerjaNeural"

    async def _generate_audio(self, text: str, voice: str) -> str:
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as temp_audio:
            temp_path = temp_audio.name
            
        try:
            communicate = edge_tts.Communicate(text, voice)
            await communicate.save(temp_path)
            
            # Read back as base64 to send to frontend
            with open(temp_path, "rb") as f:
                audio_bytes = f.read()
                return base64.b64encode(audio_bytes).decode("utf-8")
        except Exception as e:
            print(f"TTS Error: {e}")
            return ""
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    async def generate_speech(self, text: str, language: str = "english") -> str:
        # Map languages to edge-tts voices.
        voice_map = {
            "english": "en-IN-NeerjaNeural",
            "hindi": "hi-IN-SwaraNeural",    
            "telugu": "te-IN-ShrutiNeural"
        }
        
        selected_voice = voice_map.get(language.lower(), self.en_voice)
        return await self._generate_audio(text, selected_voice)

tts_service = TTSService()
