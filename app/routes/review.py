from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.review import Review
from app.schemas.review import ReviewCreate

router = APIRouter()

@router.post("/reviews")
def create_review(review: ReviewCreate, db: Session = Depends(get_db)):
    new_review = Review(**review.dict())
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    return new_review

@router.get("/reviews")
def get_reviews(db: Session = Depends(get_db)):
    return db.query(Review).all()