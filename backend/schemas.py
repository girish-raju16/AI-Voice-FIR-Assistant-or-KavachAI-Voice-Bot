from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

class MessageBase(BaseModel):
    role: str
    content: str

class MessageCreate(MessageBase):
    pass

class MessageResponse(MessageBase):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True

class ComplaintBase(BaseModel):
    pass

class ComplaintCreate(ComplaintBase):
    language: Optional[str] = "english"

class ComplaintResponse(ComplaintBase):
    id: int
    fir_token: str
    status: str
    category: Optional[str]
    language: str
    summary: Optional[str]
    extracted_data: Dict[str, Any]
    missing_fields: List[str]
    created_at: datetime
    messages: List[MessageResponse] = []

    class Config:
        from_attributes = True

class ChatRequest(BaseModel):
    fir_token: Optional[str] = None
    message: Optional[str] = None
    language: Optional[str] = "english"
    
class ChatResponse(BaseModel):
    fir_token: str
    reply: str
    audio_base64: Optional[str] = None
    is_complete: bool = False
    missing_fields: List[str] = []
    category: Optional[str] = None
    summary: Optional[str] = None
