from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.customer import Train, Booking
from app.schemas.customer import TrainCreate, BookingCreate

router = APIRouter()

@router.get("/")
def home():
    return {"message": "Railway System Running"}

@router.post("/trains")
def add_train(train: TrainCreate, db: Session = Depends(get_db)):
    new_train = Train(**train.dict())
    db.add(new_train)
    db.commit()
    db.refresh(new_train)
    return new_train

@router.get("/trains")
def get_trains(db: Session = Depends(get_db)):
    return db.query(Train).all()

@router.post("/book")
def book_ticket(data: BookingCreate, db: Session = Depends(get_db)):
    train = db.query(Train).filter(Train.id == data.train_id).first()

    if not train:
        raise HTTPException(status_code=404, detail="Train not found")

    if train.seats <= 0:
        raise HTTPException(status_code=400, detail="No seats available")

    train.seats -= 1

    booking = Booking(user=data.user, train_id=data.train_id)
    db.add(booking)
    db.commit()
    db.refresh(booking)

    return {"message": "Ticket booked", "booking": booking}

@router.get("/bookings")
def get_bookings(db: Session = Depends(get_db)):
    return db.query(Booking).all()

@router.delete("/cancel/{id}")
def cancel_booking(id: int, db: Session = Depends(get_db)):
    booking = db.query(Booking).filter(Booking.id == id).first()

    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found")

    train = db.query(Train).filter(Train.id == booking.train_id).first()
    if train:
        train.seats += 1

    db.delete(booking)
    db.commit()

    return {"message": "Booking cancelled"}