# Simple Book Management System

# Create an empty list
books = []

def addBook (title, author):
    for book in books:
        if book["title"] == title :
            print("Book already exit.")
            return
    books.append({"title": title, "author": author })
    print("Book sucessfully added!")

def deleteBook (title):
    for book in books:
        if book["title"] == title:
            books.remove(book)
            print("Books deleted sucessfully!")
    return

def searchBook(title):
    for book in books: 
        if book["title"] == title:
            print({"Books found!", book["title"], "by", book["author"]})
            return
    print("Book not found")

# Run App Continuously
while True: 
    command = input("Enter command (ADD, REMOVE, SEARCH, EXIT): ")

    # Exit Application
    if command.upper() == "EXIT":
        print("Applications Closed")
        break

    # Add Book
    elif command.upper().startswith("ADD "):
        details = command[4:]
        if "," in details:
            title, author = details.split(",", 1)
            addBook(title.strip(), author.strip())
        else:
            print("Invalid command.")
    
    #Remove Book
    elif command.upper().startswith("REMOVE "):
        title = command[7:]
        deleteBook(title.strip())

    #Search Book
    elif command.upper().startswith("SEARCH "):
        title = command[7:]
        searchBook(title.strip())

    else:
        print("Invalid input. Please select ADD, REMOVE, or SEARCH.")




