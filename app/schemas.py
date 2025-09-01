# app/schemas.py
from pydantic import BaseModel

class BookBase(BaseModel):
    title: str
    author: str
    year: int | None = None

class BookCreate(BookBase):
    pass

class BookOut(BookBase):
    id: int
    class Config:
        from_attributes = True  # (پیدانتیک v2) جایگزین orm_mode

class PaginatedBooks(BaseModel):
    total: int
    skip: int
    limit: int
    items: list[BookOut]
