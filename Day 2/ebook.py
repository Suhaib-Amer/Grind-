class Book:
    def __init__(self, title, author, genre, price):
        self.title = title
        self.author = author
        self.genre = genre
        self.price = price

    def information(self):
        return f"Author : {self.author} , Genre : {self.genre} , price : {self.price}"

    def discounted_price(self):
        return round(self.price*0.85,2)
        

b_1=Book("Harry Potter","JK Rowling","Fantasy",30)

print(b_1.information())
print(b_1.discounted_price())

class Ebook(Book):
    def __init__(self, title, author, genre, price,format,file_size):
        super().__init__(title,author,genre,price)
        self.format=format
        self.file_size=file_size

    def ebook_info(self):
        return f"Format : {self.format}, File_Size : {self.file_size}"

    def information(self):
            return super().information() + f"format : {self.format}, file_size : {self.file_size}"

class Library:

    def __init__(self,location,books=None):
        self.location=location

        if books is None:
            self.books=[]
        else:
            self.books=books

    def add_book(self,book):
        if book not in self.books:
            self.books.append(book)

    def delete_book(self,book):
        if book in self.books:
            self.books.remove(book)

    def print_books(self):
        for b in self.books:
            print(b.title)



e_1=Ebook("Percy Jackson","Random Guy","Fantasy",15,"PDF","30MB")
print(e_1.file_size)

l_1=Library("Hyderabad")
l_1.add_book(b_1)
l_1.add_book(e_1)

Library.print_books(l_1)

print(e_1.information())


    
        
