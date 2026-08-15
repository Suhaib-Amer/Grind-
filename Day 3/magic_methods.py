class Employee:

    raise_amount=1.04

    def __init__(self,first,last,pay):
        self.first=first
        self.last=last
        self.email=(first+last+"@gmail.com")
        self.pay=pay

    def fullname(self):
        return (f" {self.first} {self.last}")

    def payRaise(self):
       self.pay=round(self.pay*self.raise_amount,2)

e_1=Employee("Suhaib","Amer",50000)
e_2=Employee("Zaid","Shafiq",60000)

class Developer(Employee):
    raise_amount=1.10

    def __init__(self,first,last,pay,prog_lang):
        super().__init__(first,last,pay)
        self.prog_lang=prog_lang

d_1=Developer("Abdul","Fawaz",100000,"Python")
d_2=Developer("Asif","Nawaz",90000,"Java")

#d_1.payRaise()
#print(d_1.pay)


class Manager(Employee):
    def __init__(self,first,last,pay,employees=None):
        super().__init__(first,last,pay)
        if employees is None:
            self.employees=[]
        else:
            self.employees=employees

    def add_employees(self,emp):
        if emp not in self.employees:
            self.employees.append(emp)

    def delete_employees(self,emp):
        if emp in self.employees:
            self.employees.remove(emp)

    def print_employees(self):
        for emp in self.employees:
            print(emp.fullname())

    def __repr__(self):
        return f"'{self.fullname()}','{self.email}'"

    def __str__(self):
        return f"{self.fullname()}, {self.email}"

    def __add__(self,other):
        return self.pay+other.pay


m_1=Manager("Hajera","Sultana",90000,[e_2])
m_2=Manager("Zeke","Mohammed",65000,[e_1])

print(len(m_1))