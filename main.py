from fastapi import FastAPI, HTTPException
from datetime import date
from typing import Annotated
from datetime import datetime
from pydantic import BaseModel, PositiveInt
import psycopg2
import asyncpg
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

class Book(BaseModel):
    id: int | None
    title: str
    author: str
    edition: str
    publication: str 
    genre: str
    published_date: date

class BookUpdate(BaseModel):
    title: str | None = None 
    author: str | None = None 
    edition: str | None = None
    publication: str | None = None 
    genre: str | None = None 
    published_date: date | None = None

# get a connection
conn = psycopg2.connect(
    database="postgres",
    host="localhost",
    user="postgres",
    password="Ensmtkmtk@123P",
    port=5433,
)

# print(conn)
# create a cursor
cursor = conn.cursor()

@app.post('/table/book')
def create_table_book():
    try:
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS book(
            id SERIAL PRIMARY KEY,
            title VARCHAR(255) UNIQUE NOT NULL,
            author VARCHAR(255) NOT NULL,
            edition VARCHAR(255) NOT NULL,
            publication VARCHAR(255) NOT NULL,
            genre VARCHAR(255) NOT NULL,
            published_date DATE NOT NULL
            );
            """
        )
        conn.commit()
        return {"message": "successfull", "status":201, "detail":"Book table has been created successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail="There is some interal server error, {e}")


@app.post('/book/')
def add_books(book: Book):
    try:
        # if not book:  # redundant check because fastapi will check before running this function
        #     return HTTPException(status_code=400, detail="Book details is not available")
        book = book.model_dump()
        cursor.execute(
            """
            INSERT INTO book (title, author, edition, publication, genre, published_date)
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (book['title'],book['author'],book['edition'], book["publication"], book["genre"], book["published_date"])
        )
        conn.commit()
        return {"message": "successfull", "status_code":201, "detail":f"{book['title']} has been added successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"There is some internal server error, {e}")


@app.get('/book/')
def get_books():
    try:
        cursor.execute(
            """
            SELECT * FROM book;
            """
        )
        books = cursor.fetchall()
        print(type(books))
        return {"message": "successfull", "status_code":200, "detail":"Successfully fetched all books", "books":books}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"There is some internal server error: {e}")


@app.put('/book/{book_id}')
def update_book(book_id: int, book: BookUpdate):
    try:
        update_fields = []
        update_values = []

        updated_data = book.model_dump(exclude_unset=True)

        

        query = "UPDATE book SET "
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"There is some internal server error: {e}")

