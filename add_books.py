from utils import books

def add_books():
    book_name = input("\nEnter the name of the book: ").strip().upper()
    books.append(book_name)
    print(f"Book - {book_name} added successfully.")
