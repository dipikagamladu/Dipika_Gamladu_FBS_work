# 1. Using Modules concept
#Create a class to store book details (bid, name, price and author).
#Write a menu driven program with following options:
#a. Add Book
#b. Delete book by id
#c. Display all books
#d. Search book by id


class Book:
    books = {}

    def add(self):
        id = int(input("Enter Book ID: "))
        name = input("Enter Book Name: ")
        price = int(input("Enter Price: "))
        author = input("Enter Author: ")

        Book.books[id] = [name, price, author]
        print("Book Added")

    def delete(self):
        id = int(input("Enter Book ID: "))
        if id in Book.books:
            del Book.books[id]
            print("Book Deleted")
        else:
            print("Book Not Found")

    def display(self):
        print(Book.books)

    def search(self):
        id = int(input("Enter Book ID: "))
        if id in Book.books:
            print(Book.books[id])
        else:
            print("Book Not Found")