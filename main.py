from book import Book
from library import Library

library = Library()
while True:
    print("===== Library Management System =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Remove Book")
    print("5. Borrow Book")
    print("6. Return Book")
    print("7. Display Available Books")
    print("8. Display Borrowed Books")
    print("9. Exit")
    
    choice = input("Enter your Choice: ")

    if choice == "1":
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        isbn = input("Enter ISBN: ")
        if not Book.validate_isbn(isbn):
            print("Invalid ISBN. ISBN must contain exactly 13 digits")
            continue
        book = Book(title, author, isbn)
        library.add_book(book)

        
    elif choice == "2":
        library.display()

    elif choice == "3":
        isbn = input("Enter ISBN to search: ")
        library.search_books(isbn)

    elif choice == "4":
        isbn = input("Enter your ISBN to remove: ")
        library.remove_book(isbn)
        
    elif choice == "5":
        isbn = input("Enter your ISBN to Borrow: ")
        library.borrow_book(isbn)

    elif choice == "6":
        isbn = input("Enter your ISBN to return: ")
        library.return_book(isbn)

    elif choice == "7":
        library.display_available_books()

    elif choice == "8":
        library.display_borrowed_books()

    elif choice == "9":
        print("Thank You")
        break

    else:
        print("Invalid Choice. Try Again")

    