from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
import os
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from schemas import ComplaintResponse
from models import Complaint
from services.pdf_generator import pdf_generator

router = APIRouter()

@router.get("/complaints", response_model=List[ComplaintResponse])
def get_complaints(db: Session = Depends(get_db)):
    complaints = db.query(Complaint).order_by(Complaint.created_at.desc()).all()
    return complaints

@router.get("/complaints/{fir_token}", response_model=ComplaintResponse)
def get_complaint(fir_token: str, db: Session = Depends(get_db)):
    complaint = db.query(Complaint).filter(Complaint.fir_token == fir_token).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return complaint

@router.get("/complaints/{fir_token}/pdf")
def get_complaint_pdf(fir_token: str, db: Session = Depends(get_db)):
    complaint = db.query(Complaint).filter(Complaint.fir_token == fir_token).first()
    if not complaint:
        raise HTTPException(status_code=404, detail="Complaint not found")
        
    pdf_path = pdf_generator.generate_fir_pdf(complaint)
    
    if os.path.exists(pdf_path):
        return FileResponse(path=pdf_path, filename=f"{fir_token}.pdf", media_type="application/pdf")
    else:
        raise HTTPException(status_code=500, detail="Failed to generate PDF")

