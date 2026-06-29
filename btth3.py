from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python 101", "category": "programming",
        "year": 2021, "is_available": True},
    {"id": 2, "title": "Web Basics", "category": "web",
        "year": 2022, "is_available": False},
    {"id": 3, "title": "SQL Guide", "category": "database",
        "year": 2020, "is_available": True},
    {"id": 4, "title": "Network+", "category": "network",
        "year": 2023, "is_available": True},
    {"id": 5, "title": "Advanced Python", "category": "programming",
        "year": 2023, "is_available": True},
    {"id": 6, "title": "FastAPI Basic", "category": "web",
        "year": 2023, "is_available": True}
]


@app.get("/books/statistics")
def get_statistics():
    total_books = len(books)
    available_books = len([b for b in books if b["is_available"]])
    borrowed_books = total_books - available_books
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }


@app.get("/books/categories")
def get_categories():
    categories = list({b["category"] for b in books})
    return {"categories": categories}


@app.get("/books/latest")
def get_latest_book():
    if not books:
        return {"message": "No books available"}

    latest_book = max(books, key=lambda x: x["year"])
    return latest_book
