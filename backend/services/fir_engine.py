import uuid
import datetime
from sqlalchemy.orm import Session
from models import Complaint, Message
from services.llm_service import llm_service
from services.tts_service import tts_service

class FIREngine:
    def _generate_token(self) -> str:
        code = str(uuid.uuid4())[:8].upper()
        year = datetime.datetime.now().year
        return f"APFIR-{year}-{code}"

    async def get_or_create_complaint(self, db: Session, token: str = None, lang: str = "english") -> Complaint:
        if token:
            comp = db.query(Complaint).filter(Complaint.fir_token == token).first()
            if comp:
                return comp
            
        # Create new
        new_token = self._generate_token()
        comp = Complaint(fir_token=new_token, language=lang)
        db.add(comp)
        db.commit()
        db.refresh(comp)
        return comp

    def add_message(self, db: Session, complaint: Complaint, role: str, content: str):
        msg = Message(complaint_id=complaint.id, role=role, content=content)
        db.add(msg)
        db.commit()
        db.refresh(msg)

    async def process_interaction(self, db: Session, complaint: Complaint, user_message: str):
        # 1. Add user message
        if user_message:
             self.add_message(db, complaint, "user", user_message)

        # 2. Extract history
        history = [{"role": msg.role, "content": msg.content} for msg in complaint.messages[-10:]]

        # 3. Call LLM
        current_data = complaint.extracted_data or {}
        llm_response = llm_service.process_chat(history, current_data)

        # 4. Update complaint DB
        new_data = llm_response.get("extracted_data", {})
        merged = {**current_data, **new_data}
        
        complaint.extracted_data = merged
        complaint.missing_fields = llm_response.get("missing_fields", [])
        
        if llm_response.get("category"):
            complaint.category = llm_response["category"]
            
        if llm_response.get("summary"):
            complaint.summary = llm_response["summary"]
            
        if llm_response.get("is_complete"):
            complaint.status = "In Review"

        db.commit()
        
        # 5. Add assistant message and TTS
        reply_text = llm_response.get("next_message_to_user", "Could you provide more details?")
        self.add_message(db, complaint, "assistant", reply_text)

        # Generate audio
        audio_b64 = await tts_service.generate_speech(reply_text, complaint.language)

        return {
            "fir_token": complaint.fir_token,
            "reply": reply_text,
            "audio_base64": audio_b64,
            "is_complete": llm_response.get("is_complete", False),
            "missing_fields": complaint.missing_fields,
            "category": complaint.category,
            "summary": complaint.summary
        }

fir_engine = FIREngine()
