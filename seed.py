from app.database import SessionLocal, Base, engine
from app import models

Base.metadata.create_all(bind=engine)
db = SessionLocal()
sample = [
    models.Book(title="1984", author="George Orwell", year=1949),
    models.Book(title="Animal Farm", author="George Orwell", year=1945),
    models.Book(title="The Stranger", author="Albert Camus", year=1942),
    models.Book(title="Demons", author="Fyodor Dostoevsky", year=1872),
    models.Book(title="Crime and Punishment", author="Fyodor Dostoevsky", year=1866),
]
db.add_all(sample)
db.commit()
db.close()
print("Seeded ✅")
