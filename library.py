class Book:
    def __init__(self,title,author):        
        self.title = title
        self.author = author
        self.is_available = True
    def borrow(self):

        if self.is_available:

            self.is_available = False

            return True

        return False

    def return_book(self):

        self.is_available = True

class User:

    def __init__(self, name):

        self.name = name

        self.borrowed_books = []

    def borrow_book(self, book):

        if book.borrow():

            self.borrowed_books.append(book.title)

            print(f"{self.name} borrowed {book.title}")

        else:

            print(f"{book.title} is not available")

    def return_book(self, book):

        book.return_book()

        self.borrowed_books.remove(book.title)

        print(f"{self.name} returned {book.title}")


book1 = Book("Harry Potter", "J.K. Rowling")
book2 = Book("Percy Jackson","Rick Riordan")
book3 = Book("1984", "George Orwell")
book4 = Book("To Kill a Mockingbird", "Harper Lee")
book5 = Book("Pride and Prejudice", "Jane Austen")
book6 = Book("The Great Gatsby", "F. Scott Fitzgerald")

user1 = User("Alice")
user2 = User("Tony")
user3 = User("Vedant")
user4 = User("Isaac")

user1.borrow_book(book1)
user1.return_book(book1)
user2.borrow_book(book2)
user2.return_book(book2)
user3.borrow_book(book6)
user3.borrow_book(book5)
user3.return_book(book5)
user4.borrow_book(book5)
user1.borrow_book(book6)