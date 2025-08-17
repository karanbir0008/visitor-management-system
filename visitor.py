import datetime
import csv
import os

class visitor:
    counter = 1

    def __init__(self,visitor_id = None,name=None,city=None,phone=None,to_meet=None,email = None,time_in = None,time_out = None):
        self.visitor_id = f"V{visitor.counter:03d}"
        visitor.counter+=1
        self.name = name
        self.city = city
        self.phone = phone
        self.to_meet = to_meet
        self.email = email
        self.time_in = time_in 
        self.time_out = time_out
    
    def get_visitor_details(self):
        self.name = input("enter your name : ")
        self.city = input("enter your city : ")
        self.phone = input("enter your phone : ")
        self.to_meet = input("enter your target : ")
        self.email = input("enter your email : ")
        self.time_in = datetime.datetime.now().strftime("%H:%M")  # Auto set current time
        self.time_out = None
        print(f"Time In recorded as {self.time_in}")

    
    def to_add_csv(self):
        return [self.visitor_id,self.name,self.city,self.phone,self.to_meet,self.email,self.time_in,self.time_out]
    
    def show_visitor_details(self):
        print(f"^^^^^^^^^^^^^^^ {self.visitor_id} ^^^^^^^^^^^^^^^^^^")
        print(f"Name     : {self.name}")
        print(f"City     : {self.city}")
        print(f"Phone    : {self.phone}")
        print(f"To Meet  : {self.to_meet}")
        print(f"Email    : {self.email}")
        print(f"Time In  : {self.time_in}")
        print(f"Time Out : {self.time_out if self.time_out else 'Not Recorded'}")
        print("^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^")


    
