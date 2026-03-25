from sqlalchemy.orm import Session
from app.models.review import Review
from app.schemas.review import ReviewCreate

def create_review_service(db: Session, review: ReviewCreate):
    new_review = Review(**review.dict())
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    return new_review

def get_reviews_service(db: Session):
    return db.query(Review).all()