class Book:
    def __init__(self, title, author, copies = 3):
        self.title = title
        self.author = author
        self.copies = copies
        self.total_copies = copies
    def borrow_book(self):
        if self.copies > 0:
            self.copies -= 1
            print(f"You borrowed {self.title} . Remaining copies: {self.copies}")
        else:
            print(f"Sorry, '{self.title}' is currently Not available")
    def return_book(self):
        if self.copies < self.total_copies:
            self.copies += 1
            print(f"You returned '{self.title}'. Total copies now: {self.copies}")
        else:
            print(f"All copies of '{self.title}' are already in the lebrary! cannot.")
class EBook(Book):
    def __init__(self, title, author, file_size_mb):
        super().__init__(title, author)
        self.size_mb = file_size_mb
    def borrow_book(self):
        print(f"E-Books are always available! You can download '{self.title}' ({self.size_mb}MB) anytime.")
    def download(self):
        print(f"Downloading... {self.title} ({self.size_mb}MB.)")
class PrintedBook(Book):
    def __init__(self, title, author, return_date, payment=50, copies=3):
        super().__init__(title, author, copies)
        self.return_date = return_date
        self.payment = payment

book1 = Book("python", "abdu")
book2 = Book("django", "abrham")
book3 = EBook("java", "mubarek", 34)
book4 = PrintedBook("c++", "rebka", 6)
book1.borrow_book()
book1.borrow_book()
book1.borrow_book()
book1.return_book()
book2.return_book()
book3.borrow_book()
book3.download()
book4.return_book()