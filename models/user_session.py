from sqlalchemy import Column, String
from database import Base

class UserSession(Base):
    __tablename__ = "user_sessions"

    user_id = Column(String, primary_key=True, index=True)
    stage = Column(String)
    goal = Column(String)
    name = Column(String)
    phone = Column(String)