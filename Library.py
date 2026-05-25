from datetime import datetime

# Dictionary for books
books = {}

# Dictionary for issued books
issued_books = {}


# ---------------- ADD BOOK ----------------

def add_book():

    book_id = int(input("Enter Book ID (no.): "))

    book_name = input("Enter Book Name: ")

    author = input("Enter Author Name: ")

    books[book_id] = {
        "name": book_name,
        "author": author,
        "available": True
    }

    print("\nBook Added Successfully!")


# ---------------- SHOW BOOKS ----------------

def show_books():

    if len(books) == 0:

        print("\nNo books available!")

    else:

        print("\n========== AVAILABLE BOOKS ==========")

        for book_id, details in books.items():

            status = "Available"

            if not details["available"]:
                status = "Issued"

            print(f"""
Book ID : {book_id}
Book    : {details['name']}
Author  : {details['author']}
Status  : {status}
""")


# ---------------- ISSUE BOOK ----------------

def issue_book():

    show_books()

    book_id = int(input("Enter Book ID to Issue: "))

    if book_id in books:

        if books[book_id]["available"]:

            student = input("Enter Student Name: ")

            duration = int(input("Enter Duration (days): "))

            issue_date = datetime.now()

            issued_books[book_id] = {
                "student": student,
                "issue_date": issue_date,
                "duration": duration
            }

            books[book_id]["available"] = False

            print("\nBook Issued Successfully!")

            print(f"""
Student Name : {student}
Book Name    : {books[book_id]['name']}
Issue Date   : {issue_date.strftime('%d-%m-%Y')}
Duration     : {duration} days
""")

        else:

            print("Book already issued!")

    else:

        print("Invalid Book ID!")


# ---------------- RETURN BOOK ----------------

def return_book():

    book_id = int(input("Enter Book ID to Return: "))

    if book_id in issued_books:

        return_date = datetime.now()

        issue_data = issued_books[book_id]

        issue_date = issue_data["issue_date"]

        duration = issue_data["duration"]

        used_days = (return_date - issue_date).days

        late_days = used_days - duration

        fine = 0

        # Progressive fine per week
        if late_days > 0:

            weeks = (late_days // 7) + 1

            fine = weeks * 20

        books[book_id]["available"] = True

        del issued_books[book_id]

        print("\n========== RETURN DETAILS ==========")

        print(f"""
Book Returned Successfully!

Book Name : {books[book_id]['name']}
Used Days : {used_days}
Late Days : {max(late_days, 0)}
Fine      : ₹{fine}
""")

    else:

        print("Book was not issued!")


# ---------------- SEARCH BOOK ----------------

def search_book():

    keyword = input("Enter Book Name: ").lower()

    found = False

    for book_id, details in books.items():

        if keyword in details["name"].lower():

            found = True

            print(f"""
Book ID : {book_id}
Book    : {details['name']}
Author  : {details['author']}
""")

    if not found:

        print("No book found!")


# ---------------- MENU ----------------

def library():

    while True:

        print("\n" + "=" * 40)

        print("      LIBRARY MANAGEMENT SYSTEM BY GURPREET")

        print("=" * 40)

        print("1. Add Book")

        print("2. Show Books")

        print("3. Issue Book")

        print("4. Return Book")

        print("5. Search Book")

        print("6. Exit")

        print("=" * 40)

        choice = int(input("Enter Your Choice: "))

        print("=" * 40)

        if choice == 1:

            add_book()

        elif choice == 2:

            show_books()

        elif choice == 3:

            issue_book()

        elif choice == 4:

            return_book()

        elif choice == 5:

            search_book()

        elif choice == 6:

            print("Thank You for Using Library System!")

            break

        else:

            print("Invalid Choice!")


# ---------------- START PROGRAM ----------------

library()
