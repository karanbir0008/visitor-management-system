from register import register
from visitor_list import visitor_list

def main():
    reg = register()
    today_list = visitor_list()
    while True:
        print("\n========== Visitor Register Menu ==========")
        print("1. Add new visitor")
        print("2. Set Time-Out for a visitor")
        print("3. Find a visitor by ID")
        print("4. Show all visitors for today")
        print("5. Show total visitors for today")
        print("6. View visitor list of a past date")
        print("7. Exit")
        print("===========================================")

        choice = input("Enter your choice (1-7): ")

        if choice == '1':
            today_list.add_to_list()
        elif choice == '2':
            today_list.set_time_out()
        elif choice == '3':
            today_list.find_person()
        elif choice == '4':
            today_list.show_all_visitors()
        elif choice == '5':
            today_list.total_visitors()
        elif choice == '6':
            reg.display_content_of_file()
        elif choice == '7':
            print("Exiting... Have a nice day!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")

if __name__ == "__main__":
    main()
