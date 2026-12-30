class Book:
    def __init__(self,title,author,is_borrowed=False):
        self.title = title
        self.author = author
        self.is_borrowed = is_borrowed
    def borrow_book(self):
        if self.is_borrowed == False:
            self.is_borrowed = True
            print(f"You have borrowed {self.title}")
        else:
            print(f"{self.title} is already borrowed!")
    def return_book(self):
        if self.is_borrowed == True:
            self.is_borrowed = False
            print(f"You have returned {self.title}")
        else:
            print(f"{self.title} was not borrowed!")
    def display_info(self):
        print(f"Title: {self.title} | Author: {self.author} | Borrowed: {self.is_borrowed}")
book1 = Book("Python","abdurohman ali")
book2 = Book("Django", "abrham zemene")
book1.borrow_book()
book2.borrow_book()
book1.borrow_book()
book1.return_book()
book1.display_info()
book2.display_info()