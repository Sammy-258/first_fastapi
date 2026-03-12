from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

import models, schemas
from database import SessionLocal, engine, get_db

# 1. Create the database tables
# This line tells SQLAlchemy to look at models.py and create 
# any tables that are missing in your MySQL database.
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to your professional Library API!"}

# 2. CREATE a book (POST)
# Notice we use schemas.BookCreate for the INPUT 
# and schemas.Book for the OUTPUT (which includes the ID).
@app.post("/books/", response_model=schemas.Book)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    # Create a new SQLAlchemy model instance
    db_book = models.Book(
        title=book.title, 
        author=book.author, 
    )
    # Save it to the database
    db.add(db_book)
    db.commit()
    db.refresh(db_book) # This gets the auto-generated ID back from MySQL
    return db_book

# 3. FETCH all books (GET)
@app.get("/books/", response_model=List[schemas.Book])
def read_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    books = db.query(models.Book).offset(skip).limit(limit).all()
    return books
