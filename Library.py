import json
import os

FILE_NAME = "library.json"


class Library:
    def __init__(self):
        self.books = self.load_books()

    def load_books(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        return []

    def save_books(self):
        with open(FILE_NAME, "w") as file:
            json.dump(self.books, file, indent=4)

    def add_book(self):
        book_id = input("Enter Book ID: ")

        for book in self.books:
            if book["id"] == book_id:
                print("Book ID already exists!")
                return

        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        self.books.append({
            "id": book_id,
            "title": title,
            "author": author,
            "issued": False
        })

        self.save_books()
        print("Book Added Successfully!")

    def view_books(self):
        if not self.books:
            print("No Books Available.")
            return

        print("\n------ Library Books ------")
        for book in self.books:
            status = "Issued" if book["issued"] else "Available"
            print(f"""
Book ID : {book['id']}
Title   : {book['title']}
Author  : {book['author']}
Status  : {status}
-----------------------------""")

    def search_book(self):
        keyword = input("Enter Book Title: ").lower()

        found = False
        for book in self.books:
            if keyword in book["title"].lower():
                status = "Issued" if book["issued"] else "Available"
                print(f"""
Book ID : {book['id']}
Title   : {book['title']}
Author  : {book['author']}
Status  : {status}
""")
                found = True

        if not found:
            print("Book Not Found!")

    def issue_book(self):
        book_id = input("Enter Book ID: ")

        for book in self.books:
            if book["id"] == book_id:
                if book["issued"]:
                    print("Book Already Issued!")
                else:
                    book["issued"] = True
                    self.save_books()
                    print("Book Issued Successfully!")
                return

        print("Book Not Found!")

    def return_book(self):
        book_id = input("Enter Book ID: ")

        for book in self.books:
            if book["id"] == book_id:
                if not book["issued"]:
                    print("Book is Already Available!")
                else:
                    book["issued"] = False
                    self.save_books()
                    print("Book Returned Successfully!")
                return

        print("Book Not Found!")

    def delete_book(self):
        book_id = input("Enter Book ID: ")

        for book in self.books:
            if book["id"] == book_id:
                self.books.remove(book)
                self.save_books()
                print("Book Deleted Successfully!")
                return

        print("Book Not Found!")


library = Library()

while True:
    print("""
========= Library Management System =========
1. Add Book
2. View Books
3. Search Book
4. Issue Book
5. Return Book
6. Delete Book
7. Exit
=============================================
""")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        library.add_book()

    elif choice == "2":
        library.view_books()

    elif choice == "3":
        library.search_book()

    elif choice == "4":
        library.issue_book()

    elif choice == "5":
        library.return_book()

    elif choice == "6":
        library.delete_book()

    elif choice == "7":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please Try Again.")