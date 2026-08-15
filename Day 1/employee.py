class Employee:
    def __init__(self,first,last,pay):
        self.first=first
        self.last=last
        self.email=(first+last+"@gmail.com")
        self.pay=pay

    def fullname(self):
        return (f" {self.first} {self.last}")


e_1=Employee("Suhaib","Amer","50000")

print(e_1.fullname())