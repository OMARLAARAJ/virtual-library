def show_menu():
    """Print the six menu options."""
    print("===== Virtual Library =====")
    print("1. Add a book")
    print("2. Delete a book")
    print("3. Search for a book")
    print("4. List all books")
    print("5. Show books sorted (bonus)")
    print("6. Quit")


def add_book(library):
    """Ask for book details and append a valid book."""
    title = input("Title: ").strip()
    author = input("Author: ").strip()
    year_text = input("Year: ")
    if not title or not author:
        print("Title and author cannot be empty.")
        return
    try:
        year = int(year_text)
    except ValueError:
        print("Year must be a number.")
        return
    library.append({"title": title, "author": author, "year": year})
    print("Book added.")


def delete_book(library):
    """Delete the first book with a matching title."""
    title = input("Title to delete: ").strip().lower()
    for index, book in enumerate(library):
        if book["title"].lower() == title:
            del library[index]
            print("Book deleted.")
            return
    print("Book not found.")


def search_book(library):
    """Print all books matching the chosen field."""
    print("1. Title")
    print("2. Author")
    choice = input("Your choice: ")
    if choice == "1":
        field = "title"
    elif choice == "2":
        field = "author"
    else:
        print("Invalid choice.")
        return
    text = input("Search text: ").strip().lower()
    matches = []
    for book in library:
        if text in book[field].lower():
            matches.append(book)
    if not matches:
        print("No book found.")
        return
    for index, book in enumerate(matches, start=1):
        print_book(index, book)


def show_sorted(library):
    """Print a sorted copy of the library."""
    if not library:
        print("The library is empty.")
        return
    print("1. Year")
    print("2. Author")
    choice = input("Your choice: ")
    if choice == "1":
        ordered = sorted(library, key=lambda book: book["year"])
    elif choice == "2":
        ordered = sorted(library, key=lambda book: book["author"])
    else:
        print("Invalid choice.")
        return
    for index, book in enumerate(ordered, start=1):
        print_book(index, book)


def print_book(index, book):
    """Print one book in the display format."""
    print(f"{index}. {book['title']} — {book['author']} ({book['year']})")


def list_books(library):
    """Print all books, or the empty-library message."""
    if not library:
        print("The library is empty.")
        return
    for index, book in enumerate(library, start=1):
        print_book(index, book)


def main():
    """Run the menu loop until the user quits."""
    library = []
    while True:
        show_menu()
        choice = input("Your choice: ")
        if choice == "1":
            add_book(library)
        elif choice == "2":
            delete_book(library)
        elif choice == "3":
            search_book(library)
        elif choice == "4":
            list_books(library)
        elif choice == "5":
            show_sorted(library)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
