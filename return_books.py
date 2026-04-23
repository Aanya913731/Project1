from utils import *

def return_books():
    if len(issued_books) !=0:
        book_name = input("\nEnter the name of the book to return: ").strip().upper()
        if book_name in issued_books:
            issued_books.remove(book_name)
            books.append(book_name)
            print(f"Book - {book_name} returned successfully.")
        else:
            print("blahblahblah......")
    else:
        print("\nNo books have been issued from the library.")
        