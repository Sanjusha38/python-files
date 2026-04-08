'''class Instagram:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        print(f"Hello {self.username}, Welcome to Instagram")

anju = Instagram('anjusree', 'anju@123')
himaja = Instagram('himaja', 'himaja@123')
bhuvan = Instagram('bhuvan', 'bhuvan@123')'''


'''class Instagram:
    def __init__(self, username, password):
        self.username = username
        self.__password = password
        self._posts = []

    def get_password(self):
        return self.__password

    def set_password(self, new_password):
        self.__password = new_password


anju = Instagram('anjusree', 'anju@123')

print("Before updating :", anju.get_password())

anju.set_password('newpass123')

print("After updating :", anju.get_password())'''

'''
class Instagram:
    def __init__(self, username, password):
        self.username = username
        self.__password = password
        self._posts = []

    @property
    def myposts(self):
        return self._posts

    @myposts.setter
    def myposts(self, postname):
        self._posts.append(postname)

    def get_password(self):
        return self.__password

    def set_password(self, new_password):
        self.__password = new_password



class Instagram:
    def __init__(self, username, password):
        self.username = username
        self.__password = password
        self._posts = []

    @property
    def myposts(self):
        return self._posts

    @myposts.setter
    def myposts(self, postname):
        self._posts.append(postname)

    def get_password(self):
        return self.__password

    def set_password(self, new_password):
        self.__password = new_password


anju = Instagram("anjusree", "anju@123")

print("Initial posts:", anju.myposts)

anju.myposts = "sunset.png"
anju.myposts = "beach.mp4"

print("After adding posts:", anju.myposts)

print("Old Password:", anju.get_password())

anju.set_password("newpass123")

print("New Password:", anju.get_password())


'''












''''class Book:
    def__init__(title,author,price):
       self.title = title
       self.author = author
       self.price = price
    def  display_info(self):
        print(f"Title:{self.title}, Author:  {self.author},
print:${self.price}")
book1 = Book("Clean Code",  "Robert Martin", 450)
book1_display_info()              
'''


'''class Employee:
    def __init__(self,  name, base_salary):
        self.name = name
        self.base_salary = base_salary'''

''''class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def is_passed(self):
        avg = sum(self.marks)/ len(self.marks)
        return avg >= 40
s1 = student("Priya",[45, 56, 60])
print("Passed:" s1.is_passed())''''


'''class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0
    def deposit(self,amount):
        self.balance += amount
        
    def withdraw(self,amount):
        if amount <+ self.balance:
            self.balance -= amount
        else:
            print("Insufficient balance"})'''



'''class car:
    def __init__(self, make, mode1);
        self.make = make
        self.model = model
        self.odometer = 0
        
   def drive(self, km):
       self.odometer += km
   def show_odometer(self):
       print(f"Odometer:{self.odometer} km")'''

'''class Movie:
    def __init__(self, title, genre, rating):
        self.title = title
        self.genre = genre
        self.rating = rating
   def is_family_friendly(self):
       return self.rating < 13
print("Family Friendly:", m1.is_family_friendly())'''



''''class product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
    def apply_discount(self,percent):
        self.price -= self.price * (percent / 100)
    def show_price = price(self):
        print(f"Discounted price:{self.price})''''

'''class Temperature:
    def __init(self,celsius):
        self.celsius = celsius

    def to__fahrenheit(self):
        return (self.celsius * 9/5) + 32
    def to celsius(self, fahrenheit):
        return (fahrenheit - 32) * 5/9
     
 temp = Temperature(25)
 print("Fahrenheit:", temp.to_fahrenheit())
 print("Celsius from 98F:", temp.to_celcius(98))'''

'''class InvetoryItem:
    def __init__(self, name, quantity):
        self.name = name
        self.quantity = quantity
    def update_quantity(self, amount):
        self.quantity += amount
    def display(self):
        print(f"{self.name}: {self.quantity} in stock")'''


class Order:
    def __init__(self, order_id,status = "Pending"):
        self.order_id = order_id
        self.status = status
    def update_status(self, new_status):
        self.status = new_status
    def show_status(self):
        print(f"Order {self.order_id} status: {self.status}")




















































              

            
            
    
              
         
         
        






















    
