from pydantic import BaseModel

class TrainCreate(BaseModel):
    name: str
    source: str
    destination: str
    seats: int


class BookingCreate(BaseModel):
    user: str
    train_id: int



    