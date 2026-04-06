class Person:
    def __init__(self, name):
        self.name = name


class Member(Person):
    def __init__(self, name):
        super().__init__(name)
        self.borrowed_books = []

    def borrow_book(self, book):
        if book.available:
            book.available = False
            self.borrowed_books.append(book)
            print(f"{self.name} {book.title} kitobini oldi.")
        else:
            print("Kitob mavjud emas.")

    def return_book(self, book):
        if book in self.borrowed_books:
            book.available = True
            self.borrowed_books.remove(book)
            print(f"{self.name} {book.title} qaytardi.")

    def show_books(self):
        print(f"\n{self.name} olgan kitoblar:")
        for book in self.borrowed_books:
            print(book.title)


class Book:
    def __init__(self, title):
        self.title = title
        self.available = True


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def show_books(self):
        print("\nKutubxona kitoblari:")
        for b in self.books:
            status = "Bo'sh" if b.available else "Band"
            print(f"{b.title} - {status}")


def run_library():
    lib = Library()

    b1 = Book("Python")
    b2 = Book("AI")
    b3 = Book("Math")

    lib.add_book(b1)
    lib.add_book(b2)
    lib.add_book(b3)

    member = Member("Ali")

    lib.show_books()

    member.borrow_book(b1)
    member.borrow_book(b2)

    member.show_books()

    lib.show_books()

    member.return_book(b1)

    lib.show_books()


run_library()
