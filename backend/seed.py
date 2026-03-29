import os
import datetime
from sqlalchemy.orm import Session
from database import engine, Base, SessionLocal
from models import Complaint, ComplaintStatus

def seed_database():
    print("Checking if database needs seeding...")
    db = SessionLocal()
    try:
        count = db.query(Complaint).count()
        if count > 0:
            print(f"Database already contains {count} records. Skipping seed.")
            return

        print("Seeding database with realistic mock data...")
        
        # Case 1: Theft
        complaint1 = Complaint(
            fir_token="APFIR-2026-X1Y2Z3",
            status=ComplaintStatus.ASSIGNED.value,
            category="Theft",
            language="english",
            summary="Citizen reported theft of a blue Honda Splendor motorcycle (AP28 BS 1234) from outside the supermarket at approximately 8:00 PM yesterday.",
            extracted_data={
                "complainant_name": "Ramesh Kumar",
                "contact_number": "+91 9876543210",
                "date_and_time_of_incident": "2026-03-28 20:00:00",
                "location": "Ameerpet Supermarket, Hyderabad",
                "incident_details": "Vehicle was parked and locked. Returned 15 mins later and it was missing.",
                "stolen_items": "Honda Splendor Motorcycle"
            },
            missing_fields=[],
            created_at=datetime.datetime.utcnow() - datetime.timedelta(days=1)
        )
        
        # Case 2: Incomplete Assault
        complaint2 = Complaint(
            fir_token="APFIR-2026-A9B8C7",
            status=ComplaintStatus.SUBMITTED.value,
            category="Assault",
            language="hindi",
            summary="User reported being attacked by two unknown individuals near a bus stop but disconnected before providing exact location and time.",
            extracted_data={
                "complainant_name": "Priya Sharma",
                "incident_details": "Two men on a bike snatched handbag and pushed victim to ground. Sustained minor injuries."
            },
            missing_fields=["location", "date_and_time_of_incident", "contact_number"],
            created_at=datetime.datetime.utcnow() - datetime.timedelta(hours=5)
        )

        # Case 3: Cyber Fraud (Resolved)
        complaint3 = Complaint(
            fir_token="APFIR-2026-CYBER9",
            status=ComplaintStatus.RESOLVED.value,
            category="Cyber Crime",
            language="telugu",
            summary="Online job fraud. Victim transferred Rs. 50,000 to a fraudulent account for a virtual data entry job. Evidence logged.",
            extracted_data={
                "complainant_name": "Sriniketh V",
                "contact_number": "+91 9988776655",
                "date_and_time_of_incident": "2026-03-20 10:30:00",
                "location": "Online via Telegram app",
                "incident_details": "Paid registration fee of 50K. Scammer blocked the number immediately.",
                "financial_loss": "INR 50,000"
            },
            missing_fields=[],
            created_at=datetime.datetime.utcnow() - datetime.timedelta(days=7)
        )
        
        # Case 4: Recent In Review
        complaint4 = Complaint(
            fir_token="APFIR-2026-QWERT5",
            status=ComplaintStatus.IN_REVIEW.value,
            category="Missing Person",
            language="english",
            summary="Citizen reported their 70-year-old grandfather hasn't returned since morning walk.",
            extracted_data={
                "complainant_name": "Ananya Patel",
                "contact_number": "+91 8899001122",
                "date_and_time_of_incident": "2026-03-29 07:00:00",
                "location": "Jubilee Hills Park",
                "incident_details": "Wearing white kurta, has minor dementia.",
                "missing_person_name": "Raghav Patel",
                "age": "70"
            },
            missing_fields=[],
            created_at=datetime.datetime.utcnow() - datetime.timedelta(hours=2)
        )
        
        db.add(complaint1)
        db.add(complaint2)
        db.add(complaint3)
        db.add(complaint4)
        db.commit()
        
        print("Seeding complete! 4 dynamic cases injected into DB.")
        
    finally:
        db.close()

if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    seed_database()
