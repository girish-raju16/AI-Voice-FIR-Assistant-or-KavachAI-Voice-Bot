import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from database import Base
import enum

class ComplaintStatus(str, enum.Enum):
    SUBMITTED = "Submitted"
    IN_REVIEW = "In Review"
    ASSIGNED = "Assigned"
    RESOLVED = "Resolved"

class Complaint(Base):
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)
    fir_token = Column(String, unique=True, index=True, nullable=False)
    status = Column(String, default=ComplaintStatus.SUBMITTED.value)
    category = Column(String, nullable=True)
    language = Column(String, default="english")
    summary = Column(Text, nullable=True)
    extracted_data = Column(JSON, default={})
    missing_fields = Column(JSON, default=[])
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    messages = relationship("Message", back_populates="complaint", cascade="all, delete-orphan")

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    complaint_id = Column(Integer, ForeignKey("complaints.id"))
    role = Column(String, nullable=False) # 'user' or 'assistant'
    content = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

    complaint = relationship("Complaint", back_populates="messages")
