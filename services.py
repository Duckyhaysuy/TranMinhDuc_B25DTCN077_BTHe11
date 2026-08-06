from sqlalchemy.orm import Session
from sqlalchemy import or_
from models.book_model import BookModel
from schemas.book_schema import BookCreate, BookUpdate

def create_book(db: Session, book: BookCreate):
    new_book = BookModel(
        title=book.title,
        author=book.author,
        category=book.category,
        price=book.price,
        borrow_count=book.borrow_count,
        available_quantity=book.available_quantity
    )
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book

def get_all_books(db: Session):
    return db.query(BookModel).all()

def get_book_by_id(db: Session, book_id: int):
    return db.query(BookModel).filter(BookModel.id == book_id).first()

def update_book(db: Session, book_id: int, book: BookUpdate):
    book_db = db.query(BookModel).filter(BookModel.id == book_id).first()
    if not book_db:
        return None

    book_db.title = book.title
    book_db.author = book.author
    book_db.category = book.category
    book_db.price = book.price
    book_db.borrow_count = book.borrow_count
    book_db.available_quantity = book.available_quantity

    db.commit()
    db.refresh(book_db)
    return book_db

def delete_book(db: Session, book_id: int):
    book_db = db.query(BookModel).filter(BookModel.id == book_id).first()
    if not book_db:
        return False

    db.delete(book_db)
    db.commit()
    return True

def search_books(db: Session, query: str):
    keyword = f"%{query}%"
    return db.query(BookModel).filter(
        or_(
            BookModel.title.ilike(keyword),
            BookModel.author.ilike(keyword),
            BookModel.category.ilike(keyword))).all()

def borrow_warning(db: Session, threshold: int = 5):
    return db.query(BookModel).filter(BookModel.available_quantity <= threshold).all()

def top_borrowed(db: Session, limit: int = 5):
    return db.query(BookModel).order_by(BookModel.borrow_count.desc()).limit(limit).all()