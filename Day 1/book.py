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

