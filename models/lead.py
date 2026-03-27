from sqlalchemy import Column, String
from database import Base


class Lead(Base):
    __tablename__ = "leads"

    id = Column(String, primary_key=True, index=True)
    user_id = Column(String)
    name = Column(String)
    phone = Column(String)
    goal = Column(String)