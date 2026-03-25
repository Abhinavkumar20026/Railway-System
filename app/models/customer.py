from sqlalchemy import Column, Integer, String
from app.db.database import Base

class Train(Base):
    __tablename__ = "trains"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    source = Column(String)
    destination = Column(String)
    seats = Column(Integer)

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    user = Column(String)
    train_id = Column(Integer)