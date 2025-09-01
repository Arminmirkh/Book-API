from fastapi import FastAPI, Depends, Query
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session

from .database import SessionLocal, engine, Base
from . import models, schemas, crud

app = FastAPI(title="Books API")


Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <h2>📚 Books API</h2>
    <p>Docs: <a href="/docs">/docs</a></p>
    <p>GET /books?skip=0&limit=10</p>
    <p>POST /books</p>
    """


@app.get("/books", response_model=schemas.PaginatedBooks)
def list_books(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    total = crud.count_books(db)
    items = crud.get_books(db, skip=skip, limit=limit)
    return {"total": total, "skip": skip, "limit": limit, "items": items}


@app.post("/books", response_model=schemas.BookOut, status_code=201)
def add_book(payload: schemas.BookCreate, db: Session = Depends(get_db)):
    return crud.create_book(db, payload)
