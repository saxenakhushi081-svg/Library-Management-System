import json
#-----------------DISPLAY BOOK-------------------------------
def display_book(book):
    print("\nBook Found!")
    print("--------------------------")
    print("Title    :", book["title"])
    print("Author   :", book["author"])
    print("ISBN     :", book["isbn"])
    print("Quantity :", book["quantity"])
    print("--------------------------")

#-----------------SAVE BOOK----------------------------------

def save_books():
    with open("books.json", "w") as file:
        json.dump(books, file) 

#-----------------LOAD BOOK----------------------------------

def load_books():

    try:
        with open("books.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []                  

#----------------REMOVE BOOK---------------------------------

def remove_book():
    search = input("Enter Book Title to Remove: ")
    found = False

    for book in books:
        if search.lower() == book["title"].lower():
            books.remove(book)
            save_books()
            print("Book Removed Successfully!")  
            found = True
            break

    if not found:
        print("Book Not Found!") 

# ------------------BORROW BOOK-------------------------------
def borrow_book():
    search = input("Enter Book Title to Borrow: ")
    found=False

    for book in books:
        if search.lower() == book["title"].lower():
            found = True
            
            if book["quantity"] > 0:
                book["quantity"] -= 1
                save_books()
                print("Book Borrowed Successfully!")
                display_book(book)
            else:
                print("Book is Out of Stock!")    

                break

    if not found:
        print("Book Not Found!")  

#--------------------RETURN BOOK--------------------------------------------

def return_book():
    search = input("Enter Book Title to Return: ")
    found=False

    for book in books:
        if search.lower() == book["title"].lower():
            book["quantity"] += 1
            save_books()
            print("Book Returned Successfully!")
            display_book(book)

            found = True
            break

    if not found:
        print("Book Not Found!")

                          

books= load_books()

while True:

    print("========== LIBRARY MANAGEMENT ==========")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Remove Book")
    print("5. Borrow Book")
    print("6. Return Book")
    print("7. Exit")
    print("========================================")

    choice = int(input("Please select an option (1-7): "))


# ------------------- Add Book -------------------

    if choice == 1:
        print("You selected option 1: Add Book")
        book_name = input("Enter Book Name: ").title()
        author = input("Enter Author Name: ").title()
        isbn = input("Enter ISBN Number: ")

        duplicate = False

        for book in books:
            if isbn == book["isbn"]:
                print("ISBN already exists!")
                print("Duplicate ISBN! Book cannot be added.")
                duplicate = True
                break

        if duplicate:
            continue

        quantity = int(input("Enter Quantity: "))

        book = {
            "title": book_name, 
            "author": author,
            "isbn": isbn,
            "quantity":quantity
            }
        books.append(book)
        save_books()

        print("\nBook Added Successfully!")
        print("\nBook Details")
        print("--------------------------")
        print("Title    :", book["title"])
        print("Author   :", book["author"])
        print("ISBN     :", book["isbn"])
        print("Quantity :", book["quantity"])
        print("--------------------------") 

# ------------------- View Books -------------------

    elif choice == 2:
        print("You selected option 2: View Books")
        print("========== ALL BOOKS ==========")

        if len(books)==0:
            print("No books available in the library.")

        else:
            for index, book in enumerate(books, start=1):
                print(f"\nBook {index}")
                print("--------------------------")
                print("Title    :", book["title"])
                print("Author   :", book["author"])
                print("ISBN     :", book["isbn"])
                print("Quantity :", book["quantity"])
                print("--------------------------")

# ------------------- Search Book -------------------

    elif choice == 3:
        print("\nYou selected option 3: Seaarch Books")
        print("Search By")
        print("1. Book Title")
        print("2. ISBN Number")

        option = int(input("Enter your choice (1-2): "))

        found = False

        if option == 1:
            search = input("Enter Book Title: ")

            for book in books:
                if search.lower() == book["title"].lower():
                    print("\nBook Found!")
                    print("--------------------------")
                    print("Title    :", book["title"])
                    print("Author   :", book["author"])
                    print("ISBN     :", book["isbn"])
                    print("Quantity :", book["quantity"])
                    print("--------------------------")
                    found = True

        elif option == 2:
            search = input("Enter ISBN Number: ")

            for book in books:
                if search == book["isbn"]:
                    print("\nBook Found!")
                    print("--------------------------")
                    print("Title    :", book["title"])
                    print("Author   :", book["author"])
                    print("ISBN     :", book["isbn"])
                    print("Quantity :", book["quantity"])
                    print("--------------------------")
                    found = True

        else:
            print("Invalid Search Option!")

        if not found:
            print("Book not found!")

# ------------------- Remove Book -------------------

    elif choice == 4:
        print("\nYou selected option 4: Remove Book")
        remove_book()

# ------------------- Borrow Book -------------------

    elif choice == 5:
        print("\nYou selected option 5: Borrow Book")
        borrow_book()       

# ------------------- Return Book -------------------

    elif choice == 6:
        print("\nYou selected option 6: Return Book")
        return_book()

# ------------------- Exit -------------------

    elif choice == 7:
        print("\n========================================")
        print("Thank you for using the")
        print("Library Management System!")
        print("Have a Great Day! 📚")
        print("========================================")
        break

    else:
        print("\n========================================")
        print("Invalid Choice!")
        print("Please enter a valid option (1-7).")
        print("========================================")


