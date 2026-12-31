# Practice Case Study: Library Management System (20 marks)

import random
import datetime
from threading import Thread
class Book:
    def __init__(self,bid,bname,auther,price):
        self.bid=bid
        self.bname=bname
        self.auther=auther
        self.__price=price

    def display(self):
        print("book id:",self.bid)
        print("book name:",self.bname)
        print("book auther:",self.auther)
        print("book price:",self.__price)

    def get_price(self):
        return self.__price 
    def set_price(self,price):
        self.__price=price   

def calculate_fine(days):
       
        if days>10:
            fine=days*20
        else:
            fine=days*10 
        return fine 

#inheritance
class Textbook(Book):
    def __init__(self,bid,bname,auther,price,subject):
        super().__init__(bid,bname,auther,price)
        self.subject=subject

    def display(self):
        super().display()
        print("subject:",self.subject)    

#container
class Library:
    def __init__(self):
     self.books=[]

    def add_book(self,book):
        self.books.append(book)

    def display(self):
        if not self.books:
            print("list is empty")
        else:
            for book in self.books:
                book.display()





bid=random.randint(1000,9999)
b1=Book(bid,"python","abhi",500)
b2=Book(102,"java","sharma",500)
b1.display()
print("old price:",b1.get_price())
b1.set_price(800)
print("new price:",b1.get_price())

try:
    price=-500
    if price<=0:
        raise ValueError("cant be negative or zero")
    b2=Book(102,"java","sharma",-500)
    b2.display()
except ValueError as e:
    print(e)

days=15
fine=calculate_fine(days)
print("total fine",fine)

t1=Textbook(101,"python","abhi",500,"programming")
t1.display()

l1=Library()
l1.add_book(b1)
l1.add_book(b2)

l1.display()

today=datetime.date.today()
print("todays date:",today)


