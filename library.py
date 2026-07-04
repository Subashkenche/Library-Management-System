from book import Book

class Library:

    def __init__(self):
        self.books = []

    def add_book(self, book):
        for existing_book in self.books:
            if existing_book.isbn == book.isbn:
                print("Book with this ISBN already exists")
                return
            
        self.books.append(book)
        print("Book added successfully")

    def display(self):
        if not self.books:
            print("Book is not there in library")
            return
        
        for book in self.books:
            print(book.title)
            
    def search_books(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                print("\n Book Found")
                print(f"Title: {book.title}")
                print(f"Author: {book.author}")
                print(f"ISBN: {book.isbn}")
                print(f"Available: {book.available}")
                return
            
        print("Book not Found")

    def remove_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                self.books.remove(book)
                print("Book removed Successfully.")
                Book.total_books -= 1
                return
        
        print("Book not Found")
            
    def borrow_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                if book.available:
                    book.available = False
                    print("Book Bowwored Successfully.")
                    return
                else:
                    print('Book already Borrowed')
                    return
        print("Book not Found")

    def return_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                if not book.available:
                    book.available = True
                    print("Book returned successfully")
                    return
                else:
                    print("Book was not Borrowed")
                    
        print("Book not Found")

    def display_available_books(self):
        found = False
        for book in self.books:
            if book.available:
                print(f"Title: {book.title}")
                print(f"Author: {book.author}")
                print(f"ISBN: {book.isbn}")
                print(f"Available: {book.available}")
                print("-" * 30)
                found = True
        if not found:
            print("No books are currently available")

    def display_borrowed_books(self):
        found = False

        for book in self.books:
            if not book.available:
                print(f"Title: {book.title}")
                print(f"Author: {book.author}")
                print(f"ISBN: {book.isbn}")
                print(f"Available: {book.available}")
                found = True
        
        if not found:
            print("No books are Borrowed")

