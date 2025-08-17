import os
from visitor import visitor
from visitor_list import visitor_list
import csv
import datetime
import os

class register:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.list_of_csv_files = []
    
    def add_csv_file(self,list_object):
        if os.path.exists(list_object.name_of_list) :
            self.size+=1
            self.list_of_csv_files.append(list_object)
            if self.head == None and self.tail == None :
                self.head = self.tail = list_object
                list_object.next = None
                list_object.prev = None
            else:
                list_object.next = self.head
                list_object.prev = self.tail
                self.tail.next = list_object
                self.head.prev = list_object

                self.tail = list_object
    
    def display_content_of_file(self):
        given_date = input("enter the date to search in dd-mm-yyyy formate : ")
        target_file = f"{given_date}.csv"
        for file in self.list_of_csv_files:
            if file.name_of_list == target_file :
                file.show_all_visitors()
                return
        print("invalid date formate")
    

