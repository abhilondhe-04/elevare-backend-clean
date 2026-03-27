from database import SessionLocal
from models.user_session import UserSession


def get_user_session(user_id: str):
    db = SessionLocal()

    session = db.query(UserSession).filter(UserSession.user_id == user_id).first()

    if not session:
        session = UserSession(
            user_id=user_id,
            stage="start",
            goal=None,
            name=None,
            phone=None
        )
        db.add(session)
        db.commit()
        db.refresh(session)

    db.close()
    return session


def update_user_session(user_id: str, key: str, value):
    db = SessionLocal()

    session = db.query(UserSession).filter(UserSession.user_id == user_id).first()

    if session:
        setattr(session, key, value)
        db.commit()

    db.close()