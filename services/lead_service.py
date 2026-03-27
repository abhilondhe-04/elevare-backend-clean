import uuid
from database import SessionLocal
from models.lead import Lead


def create_lead(user_id: str, name: str, phone: str, goal: str):

    db = SessionLocal()

    new_lead = Lead(
        id=str(uuid.uuid4()),
        user_id=user_id,
        name=name,
        phone=phone,
        goal=goal
    )

    db.add(new_lead)
    db.commit()
    db.close()
    