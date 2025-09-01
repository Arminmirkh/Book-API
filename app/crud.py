# app/crud.py
from sqlalchemy.orm import Session
from . import models, schemas

def count_books(db: Session) -> int:
    return db.query(models.Book).count()

def get_books(db: Session, skip: int = 0, limit: int = 10):
    return db.query(models.Book).offset(skip).limit(limit).all()

def create_book(db: Session, book: schemas.BookCreate):
    obj = models.Book(**book.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj