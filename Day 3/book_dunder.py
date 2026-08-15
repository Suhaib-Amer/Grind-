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

    def __repr__(self):
        return f"{type(self).__name__}({self.title}, {self.author} , {self.genre} , {self.price})"

    def __str__(self):
        return self.information()
        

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

    def __repr__(self):
            parent_repr=super().__repr__()
            return parent_repr[:-1] + f", {self.format} , {self.file_size})"
    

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

    def __repr__(self):
        return f"Library({self.location},{self.books})"

    def __str__(self):
        return f"Location: {self.location}, Books: {self.books}"

    def __len__(self):
        return len(self.books)

    def __add__(self,others):
        return Library(self.location+ " " + others.location,self.books+others.books)



l_1=Library("Hyderabad")
l_1.books.append("Harry Potter")
l_1.books.append("Percy Jackson")
l_1.books.append("Diary of a wimpy Kid")

l_2=Library("Chicago")
l_2.books.append("Oddyseus")
l_2.books.append("Shoe Man")
l_2.books.append("Random Book")

print(len(l_1))

l_3=(l_1+l_2)

print(l_3.books)
print(l_3)


    
        
