class Book:
    def __init__(self, title, author, is_borrowed= False):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed
    def borrow_book(self):
        if self.is_borrowed == False:
            self.is_borrowed = True
            print(f"You have successfully borrowed")
        else:
            print(f"{self.title} is currently not available!")
    def return_book(self):
        if self.is_borrowed == True:
            self.is_borrowed = False
            print(f"You have returned {self.title}")
        else:
            print(f"{self.title} was not borrowed!")
class EBook(Book):
    def __init__(self, title, author, file_size_mb):
        super().__init__(title, author)
        self.file_size_mb = file_size_mb
    def download(self):
        print(f"Downloading {self.title} ({self.file_size_mb}MB.)")
    def borrow_book(self):
        if self.is_borrowed == True or self.is_borrowed == False:
            print(f"You have successfully borrowed")
        print(f"E-Books are always available! You can download {self.title} anytime.")
class PrintedBook(Book):
    def __init__(self, title, author, return_date, payment = 20, is_borrowed=False):
        super().__init__(title, author, is_borrowed)
        self.return_date = return_date
        self.payment = payment
    def borrow_book(self):
        if self.is_borrowed == False:
            self.is_borrowed = True
            print(f"You have successfully borrowed If it's more than {self.return_date} days late, the penalty is (50%) of the {self.payment} ETB")
        else:
            print(f"{self.title} is currently not available!")
    def return_book(self):
        if self.is_borrowed == True :
            self.is_borrowed = False
            print(f"You have returned {self.title}")
        else:
            print(f"{self.title} was not borrowed!")
book1 = Book("Python", "abdurohman")
book2 = EBook("Django", "abduselam", 20)
book3 = PrintedBook("java" ,"abrham",6)
book1.borrow_book()
book1.borrow_book()
book2.borrow_book()
book2.borrow_book()
book2.download()
book3.borrow_book()
book3.return_book()