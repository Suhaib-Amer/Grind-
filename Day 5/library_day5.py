from typing import Optional
class Book:
    def __init__(self, title:str, author:str , genre:str , price:float) -> None:
        self.title = title
        self.author = author
        self.genre = genre
        self.price = price

    def information(self) -> str:
        return f"Author : {self.author} , Genre : {self.genre} , price : {self.price}"

    def discounted_price(self) -> float:
        return round(self.price*0.85,2)

    @classmethod
    def from_string(cls,str1:str) -> "Book":
        title,author,genre,price=str1.split("-")
        if not Book.price_validation(price):
            raise ValueError(f"Invalid price")
        else:
            return cls(title,author,genre,float(price))

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self,value:float) -> None:
        if not Book.price_validation(value):
            raise ValueError(f"Invalid price")
        else:
            self._price=float(value)

    @staticmethod
    def price_validation(price:float) -> bool:
        try:
            if float(price) >=0:
                return True
            else:
                return False
        except ValueError:
            return False

    def __repr__(self):
        return f"{self.author} ,{self.genre} ,{self.price}"

    def __str__(self):
        return self.information()
        

b_1=Book("Harry Potter","JK Rowling","Fantasy",30)

print(b_1.information())
print(b_1.discounted_price())

class Ebook(Book):
    def __init__(self, title:str, author:str, genre:str, price:float,file_format:str,file_size:str) -> None:
        super().__init__(title,author,genre,price)
        self.file_format=file_format
        self.file_size=file_size

    def ebook_info(self) -> str:
        return f"Format : {self.file_format}, File_Size : {self.file_size}"

    def information(self) -> str:
            return super().information() + f"format : {self.file_format}, file_size : {self.file_size}"

    def __repr__(self):
            return f"{self.author} ,{self.genre} ,{self.price} ,{self.file_format} ,{self.file_size}"
    
    def __str__(self):
            return self.information()

class Library:

    def __init__(self,location:str,books:Optional[list["Book"]]=None) -> None:
        self.location=location

        if books is None:
            self.books=[]
        else:
            self.books=books

    def add_book(self,book:"Book") -> None:
        if book not in self.books:
            self.books.append(book)

    def delete_book(self,book:"Book") -> None:
        if book in self.books:
            self.books.remove(book)

    def print_books(self) -> None:
        for b in self.books:
            print(b.title)

    def find_book(self,keyword:str) -> list["Book"]:
        matched_keyword=[]
        for i in self.books:
            if keyword.lower() in i.title.lower():
                matched_keyword.append(i)

        return matched_keyword





e_1=Ebook("Percy Jackson","Random Guy","Fantasy",15,"PDF","30MB")
print(e_1.file_size)

l_1=Library("Hyderabad")
l_1.add_book(b_1)
l_1.add_book(e_1)

Library.print_books(l_1)

print(e_1.information())


    
        
new_book = Book.from_string("Dune-Frank Herbert-SciFi-25")
print(new_book.information())
print(new_book.discounted_price())


new_book.price=30
print(new_book.information())
print(new_book.discounted_price())


try:
    e_1.price=-10
except ValueError as e:
    print("Correct caught:",e)


search_test=l_1.find_book("Harry")
for b in search_test:
    print(b.title)


search_test=l_1.find_book("xyz")
if search_test:
    for b in search_test:
        print(b.title)
else:
    print("Not found")

print(repr(b_1))


print(b_1)
print(e_1)