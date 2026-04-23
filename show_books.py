from utils import books

def show_books():
    if len(books) == 0:
        print("\nNo books available in the library.")
    else:
        print("\nAvailable Books in the Library:")
        for _ in books:
            print(_)