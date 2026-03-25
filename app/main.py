from fastapi import FastAPI
from app.routes.customer import router as customer_router
from app.db.database import Base, engine

app = FastAPI()

# Create all tables in the database
Base.metadata.create_all(bind=engine)

app.include_router(customer_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)


    