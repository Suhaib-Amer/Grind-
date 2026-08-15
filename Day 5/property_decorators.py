class Employee:

    raise_amount=1.04

    def __init__(self,first,last,pay):
        self.first=first
        self.last=last
        self.pay=pay

    @property
    def fullname(self):
        return (f" {self.first} {self.last}")

    @fullname.setter
    def fullname(self,name):
        first,last=name.split(" ")
        self.first=first
        self.last=last

    @fullname.deleter
    def fullname(self):
        print("Deleted name")
        self.first=None
        self.last=None


    def payRaise(self):
       self.pay=round(self.pay*self.raise_amount,2)

    @classmethod
    def set_raiseamount(cls,amount):
        cls.raise_amount=amount

    @classmethod
    def from_string(cls,str1):
        first,last,pay=str1.split('-')
        return cls(first,last,float(pay))

    @staticmethod
    def weekday_or_not(day):
        if day.weekday() == 5 or day.weekday() == 6:
            print(True)
        else:
            print(False)

    @property
    def email(self):
        return f"{self.first}.{self.last}@gmail.com"
        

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
            print(emp.fullname)

    def __repr__(self):
        return f"'{self.fullname}','{self.email}'"

    def __str__(self):
        return f"{self.fullname}, {self.email}"

    def __add__(self,other):
        return self.pay+other.pay


m_1=Manager("Hajera","Sultana",90000,[e_2])
m_2=Manager("Zeke","Mohammed",65000,[e_1])

Employee.set_raiseamount(1.15)

print(e_1.raise_amount)
print(d_1.raise_amount)
print(m_1.raise_amount)

emp_4=Employee.from_string('Rishika-Reddy-950000')

print(emp_4.fullname)

print(e_1.email)


"""import datetime
date1=datetime.date(2016,8,17)

Employee.weekday_or_not(date1)"""

print(e_1.fullname)

e_1.fullname="Mohammed Rasheed"
print(e_1.fullname)