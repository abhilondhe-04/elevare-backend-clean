from models.lead import Lead
from fastapi import FastAPI
from pydantic import BaseModel
from services.conversation_engine import generate_reply
from database import engine
from models.user_session import Base

app = FastAPI()

Base.metadata.create_all(bind=engine)
# Request body model
class WebhookRequest(BaseModel):
    user_id: str
    message: str


@app.get("/")
def root():
    return {"message": "Elevare Backend Running"}


@app.post("/webhook")
async def webhook(data: WebhookRequest):

    reply = generate_reply(data.user_id, data.message)

    return {
        "reply": reply
    }

from database import SessionLocal
from models.lead import Lead


@app.get("/leads")
def get_leads():
    db = SessionLocal()
    leads = db.query(Lead).all()
    db.close()

    return [
        {
            "id": lead.id,
            "user_id": lead.user_id,
            "name": lead.name,
            "phone": lead.phone,
            "goal": lead.goal
        }
        for lead in leads
    ]

from datetime import datetime
from database import SessionLocal
from models.lead import Lead


@app.get("/analytics")
def get_analytics():
    db = SessionLocal()

    leads = db.query(Lead).all()

    total_leads = len(leads)
    weight_loss = len([l for l in leads if l.goal == "weight loss"])
    muscle_gain = len([l for l in leads if l.goal == "muscle gain"])

    db.close()

    return {
        "total_leads": total_leads,
        "weight_loss_leads": weight_loss,
        "muscle_gain_leads": muscle_gain
    }