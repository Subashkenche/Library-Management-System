class Book:
    total_books = 0

    def __init__(self, title, author, isbn):
        self.__title = title
        self.__author = author
        self.__isbn = isbn
        self.__available = True

        Book.total_books += 1

    @property
    def title(self):
        return self.__title
    
    @property
    def author(self):
        return self.__author
    
    @property
    def isbn(self):
        return self.__isbn
    
    @property
    def available(self):
        return self.__available
    
    @available.setter
    def available(self, value):
        self.__available = value

    @staticmethod
    def validate_isbn(isbn):
        return len(isbn) == 13 and isbn.isdigit()
    