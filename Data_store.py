
import json
import os

FILE_NAME = "books.json"


def load_books():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_books(books):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(books, file, ensure_ascii=False, indent=4)


def add_book(title, genre, rating):
    books = load_books()

    new_id = max([book["id"] for book in books], default=0) + 1

    new_book = {
        "id": new_id,
        "title": title,
        "genre": genre,
        "rating": rating
    }

    books.append(new_book)
    save_books(books)


def update_book(book_id, title, genre, rating):
    books = load_books()

    for book in books:
        if book["id"] == book_id:
            book["title"] = title
            book["genre"] = genre
            book["rating"] = rating
            save_books(books)
            return True

    return False


def delete_book(book_id):
    books = load_books()

    new_books = [book for book in books if book["id"] != book_id]

    if len(new_books) == len(books):
        return False

    save_books(new_books)
    return True
