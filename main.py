from fastapi import FastAPI
from typing import Optional
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Defining middleware for being able to fetch with port 8000 with port 5500 (using "live server")

app.add_middleware(
    CORSMiddleware,
    allow_origins= [
    "http://localhost:5500",
    "http://127.0.0.1:5500",
     "null" ],             # Allows specific origins
    allow_credentials=True,
    allow_methods=["*"],               # Allows all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],               # Allows all headers
)

# Defining books for search
books = [
{"title": "Hello Beautiful", "author": "Ann Napolitano", "first_publish_year": 2023},
{"title": "Poems verses words of rhyme", "author": "Jumpin Media Books", "first_publish_year": 2018},
{"title": "8 Rules of Love", "author": "Jay Shetty", "first_publish_year": 2023},
{"title": "Automate the Boring Stuff with Python", "author": "Al Sweigart", "first_publish_year": 2015}
]

# Defining first hand learning tests
@app.get("/")
def read_root():
    return {"message": "Hello World!"}

@app.get("/hello/{name}")
def hello_path(name: str):
    return {"message": f"Hello {name}!"}

@app.get("/hello")
def hello_query(name: str = "Guest"):
    return {"message": f"Hello {name}!"}

# Defining search
@app.get("/search/")
def search(q: Optional[str]):
    if q:
        query = [
            book
            for book in books
            if q.lower() in book["title"].lower()
            or q.lower() in book["author"].lower()
            or (q in str(book["first_publish_year"]) if q.isdigit() else False)
        ]

        return query
    else:
        return books
