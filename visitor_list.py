from visitor import visitor
import csv
import datetime
import os

class visitor_list:
    def __init__(self):
        self.name_of_list = datetime.datetime.now().strftime("%d-%m-%y.csv")
        self.next = None
        self.prev = None
        self.list_of_visitors = []

    def add_to_list(self):
        new_visitor = visitor()
        new_visitor.get_visitor_details()
        self.list_of_visitors.append(new_visitor)
        file_exists = os.path.exists(self.name_of_list) 
        with open(self.name_of_list,"a",newline="") as file:
            writer = csv.writer(file)
            if not file_exists or os.path.getsize(self.name_of_list) == 0 :
                writer.writerow(["VISITOR ID","NAME","CITY","PHONE","TO MEET","EMAIL","TIME IN","TIME OUT"])
            writer.writerow(new_visitor.to_add_csv())
    
    def find_person(self):
        search_id = input("enter the visitor id : ")
        for visitor in self.list_of_visitors:
            if visitor.visitor_id == search_id:
                visitor.show_visitor_details()
                return
            
        print("no such visitor found or invalid visitor id")
    
    def total_visitors(self):
        no_of_visitors = len(self.list_of_visitors)
        print(f"The total number of visitors in {self.name_of_list} are {no_of_visitors}")

    
    def show_all_visitors(self):
        for visitor in self.list_of_visitors:
            visitor.show_visitor_details()
    
    def set_time_out(self):
        give_id = input("give your visitor id please : ")
        found = False
        for visitor in self.list_of_visitors:
            if visitor.visitor_id == give_id:
                found = True
                visitor.time_out = datetime.datetime.now().strftime("%H:%M")
                break
        if not found:    
            print("invalid given visitor id")

        if found:
            with open(self.name_of_list,"w",newline="") as file:
                writer = csv.writer(file)
                writer.writerow(["VISITOR ID", "NAME", "CITY", "PHONE", "TO MEET", "EMAIL", "TIME IN", "TIME OUT"])
                for v in self.list_of_visitors:
                    writer.writerow(v.to_add_csv())




    def display_function():
        today_list = visitor_list()
        while True:
            print("^^^^^^^^^^^^options are given below^^^^^^^^^^^^^^")
            print("1. adding person to the todays list")
            print("2. finding a person in a list")
            print("3. find total no. of visitors")
            print("4. to show all visitors in the list")
            print("5. set time out of a id")
            print("6. exit")
            print("^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^")

            choice = input("enter your choice : ")

            if choice == "1":
                today_list.add_to_list()
            elif choice == "2":
                today_list.find_person()
            elif choice == "3":
                today_list.total_visitors()
            elif choice == "4":
                today_list.show_all_visitors()
            elif choice == "5":
                today_list.set_time_out()
            elif choice == "6":
                print("we are exiting......")
                break
            else:
                print("enter a valid option")

start = input("should we start enter yes or no : ")
if start.lower() == "yes":
    visitor_list.display_function()



            



    



        
    


