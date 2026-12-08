

from book import Book

b = Book()

while True:
    print("\n===== BOOK MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Delete Book")
    print("3. Display All Books")
    print("4. Search Book by ID")
    print("5. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:
        b.add_book()

    elif ch == 2:
        b.delete_book()

    elif ch == 3:
        b.display_books()

    elif ch == 4:
        b.search_book()

    elif ch == 5:
        print("Thank you!")
        break

    else:
        print("Invalid choice! Please try again.")
