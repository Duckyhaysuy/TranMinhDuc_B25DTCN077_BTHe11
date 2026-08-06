from typing import List
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models.book_model import BookModel
from schemas.book_schema import BookCreate, BookUpdate, BookResponse
from services.book_service import (
    create_book,
    get_all_books,
    get_book_by_id,
    update_book,
    delete_book,
    search_books,
    borrow_warning,
    top_borrowed
)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Management API", version="1.0.0")

@app.post("/api/v1/books",response_model=BookResponse,status_code=status.HTTP_201_CREATED)
def create_book_api(book: BookCreate, db: Session = Depends(get_db)):
    return create_book(db, book)

@app.get("/api/v1/books",response_model=List[BookResponse])
def get_books_api(db: Session = Depends(get_db)):
    return get_all_books(db)

@app.get("/api/v1/books/{book_id}",response_model=BookResponse)
def get_book_api(book_id: int, db: Session = Depends(get_db)):
    book = get_book_by_id(db, book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.put("/api/v1/books/{book_id}",response_model=BookResponse)
def update_book_api(
    book_id: int,
    book: BookUpdate,
    db: Session = Depends(get_db)
):
    updated = update_book(db, book_id, book)
    if not updated:
        raise HTTPException(status_code=404, detail="Book not found")
    return updated

@app.delete("/api/v1/books/{book_id}")
def delete_book_api(book_id: int, db: Session = Depends(get_db)):
    deleted = delete_book(db, book_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Book deleted successfully"}

@app.get("/api/v1/books/search",response_model=List[BookResponse])
def search_books_api(query: str, db: Session = Depends(get_db)):
    return search_books(db, query)

@app.get("/api/v1/books/borrow-warning",response_model=List[BookResponse])
def borrow_warning_api(threshold: int = 5,db: Session = Depends(get_db)):
    return borrow_warning(db, threshold)

@app.get("/api/v1/books/top-borrowed",response_model=List[BookResponse])
def top_borrowed_api(limit: int = 5,db: Session = Depends(get_db)):
    return top_borrowed(db, limit)