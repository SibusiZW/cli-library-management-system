# import necessary libraries
import json
import datetime
import sys

# Class which handles the system's activities
class LMS:
    def __init__(self):
        self.books = []
        self.borrowed_books = []
        self.users = []

    def invalid_option_response(self, option):
        print(f"{option} is an ivalid choice. Choose a whole number from 1-8")
        main()
    
    def add_book(self, isbn: int, name: str, author: str, date_registered):
        book = {'ISBN': isbn, "Name": name, "Author": author, "Date": date_registered}
        self.books.append(book)
        print("Book added succesfully!\n")
        main()

    def add_user(self, user_id: str, user_name: str, sub_type: str, date_registered):
        user = {"User ID": user_id, "User Name": user_name, "Subscription Type": sub_type, "Date": date_registered}
        self.users.append(user)
        print("User added succesfully!\n")
        main()

    def issue_book(self, isbn: int, name: str, borrower: str, borrowed_on: str, return_due: str):
        borrowed_book = {'ISBN': isbn, 'Name': name, 'Borrowed by': borrower, 'Borrowed on': borrowed_on, 'Return by': return_due}
        self.borrowed_books.append(borrowed_book)
        print("Book issued succesfuly!\n")
        main()

    def view_books(self):
        for i, book in enumerate(self.books, start=1):
            print(f"\nBook #{i}")
            print(f"Book ISBN: {book['ISBN']}")
            print(f"Book Name: {book['Name']}")
            print(f"Book Author: {book['Author']}")
            print(f"Registration Date: {book['Date']}\n")
        main()

    def view_users(self):
        for i, user in enumerate(self.users, start=1):
            print(f"\nUser #{i}")
            print(f"User ID: {user['User ID']}")
            print(f"User Name: {user['User Name']}")
            print(f"Subscription Plan: {user['Subscription Type']}")
            print(f"Registration Date: {user['Date']}\n")
        main()

    def view_borrowed_books(self):
        for i, borrowed_book in enumerate(self.borrowed_books, start=1):
            print(f"\nBorrowed Book #{i}")
            print(f"ISBN: {borrowed_book['ISBN']}")
            print(f"Book Name: {borrowed_book['Name']}")
            print(f"Borrowed by: {borrowed_book['Borrowed by']}")
            print(f"Borrowed on: {borrowed_book['Borrowed on']}")
            print(f"To be returned on: {borrowed_book['Return by']}\n")
        main()

    def save_info_to_file(self):
        try:
            with open('library_books.json', 'w') as f:
                json.dump(self.books, f, indent=4)
            with open('library_borrowed_books.json', 'w') as f:
                json.dump(self.borrowed_books, f, indent=4)
            with open('library_users.json', 'w') as f:
                data = self.users
                json.dump(self.users, f, indent=4)
            print("Data saved succesfully\n")
        except json.decoder.JSONDecodeError:
            print("Couldn't save info")
        main()

    def exit_program(self):
        c = str(input("Are you sure you want to exit? (yes/no)")).lower()
        if c == 'yes':
            sys.exit(0)
        else:
            main()

    def merge_data(self):
        try:
            with open('library_books.json', 'r') as f:
                data = json.load(f)
                self.books = data
            with open('library_borrowed_books.json', 'r') as f:
                data = json.load(f)
                self.borrowed_books = data
            with open('library_users.json', 'r') as f:
                data = json.load(f)
                self.users = data
        except FileNotFoundError:
            print("Couldn't merge data starting afresh")

# New instance of the LMS class
lms = LMS()
lms.merge_data() # Adds info to the arrays which store informatio for the system

# Main entry point for the program
def main():
    print("==================================================Library Management System==================================================")
    print("\t\t\tChoose option 7 to save information before exiting the system\t\t\t")

    # Display options for the user
    
    print("1. Add Book")
    print("2. Register User")
    print("3. Issue A Book To A User")
    print("4. View Books")
    print("5. View Users")
    print("6. View Borrowed Books")
    print("7. Save Data")
    print("8. Exit Program")

    # Prompt the user to select an option
    option = str(input("Please select an option by entering it's number\n"))

    if option == '1':
        book_isbn = int(input("Enter Book ISBN: "))
        book_name = str(input("Enter Book Name: "))
        book_author = str(input("Enter Book Author: "))
        date = datetime.date.today().isoformat()

        lms.add_book(book_isbn, book_name, book_author, date)
    elif option == '2':
        user_id = str(input("Enter User ID: "))
        user_name = str(input("Enter User Name: "))
        subscription = str(input("Subscription Mode: "))
        date = datetime.date.today().isoformat()

        lms.add_user(user_id, user_name, subscription, date)
    elif option == '3':
        book_isbn = int(input("Enter Book ISBN: "))
        book_name = str(input("Enter Book Name: "))
        user_name = str(input("Enter Borrower Name: "))
        borrowed_date = datetime.date.today()
        return_date = borrowed_date + datetime.timedelta(days=30)
        lms.issue_book(book_isbn, book_name, user_name, borrowed_date.isoformat(), return_date.isoformat())
    elif option == '4':
        lms.view_books()
    elif option == '5':
        lms.view_users()
    elif option == '6':
        lms.view_borrowed_books()
    elif option == '7':
        lms.save_info_to_file()
    elif option == '8':
        lms.exit_program()
    else:
        lms.invalid_option_response(option)

# Run the program
if __name__ == "__main__":
    main()