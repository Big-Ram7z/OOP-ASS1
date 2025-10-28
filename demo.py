"""
Library Management System - Demo Script
======================================



Author: Library Management System
Date : 2025
"""

from operations import Library


def print_separator(title: str):
    """Print a formatted separator with title."""
    print(f"\n{'='*60}")
    print(f" {title}")
    print(f"{'='*60}")


def print_library_status(library: Library):
    """Print current library status."""
    status = library.get_library_status()
    print(f"\nLibrary Status:")
    print(f"   Total Books: {status['total_books']}")
    print(f"   Total Members: {status['total_members']}")
    print(f"   Total Copies: {status['total_copies']}")
    print(f"   Available Copies: {status['available_copies']}")
    print(f"   Borrowed Copies: {status['borrowed_copies']}")


def print_books(library: Library, title: str = "Books"):
    """Print all books in the library."""
    books = library.list_books()
    print(f"\n{title}:")
    if not books:
        print("   No books in library")
    else:
        for i, book in enumerate(books, 1):
            print(f"   {i}. {book}")


def print_members(library: Library, title: str = "Members"):
    """Print all members in the library."""
    members = library.list_members()
    print(f"\n {title}:")
    if not members:
        print("   No members in library")
    else:
        for i, member in enumerate(members, 1):
            print(f"   {i}. {member}")


def main():
    """Main demo function."""
    print("Welcome to the Library Management System Demo!")
    print("This demo will showcase all the features of the system.")

    # Create a new library
    library = Library()
    print_separator("1. CREATING LIBRARY")
    print("New library created successfully!")
    print_library_status(library)

    # Add books
    print_separator("2. ADDING BOOKS")
    books_to_add = [
        ("978-0143127741", "Atomic Habits", "James Clear", "Non-Fiction", 3),
        ("978-0590353427", "Harry Potter and the Sorcerer’s Stone", "J.K. Rowling", "Fiction", 4),
        ("978-1501127625", "The Alchemist", "Paulo Coelho", "Fiction", 2),
        ("978-0062316110", "Sapiens", "Yuval Noah Harari", "Non-Fiction", 3),
        ("978-1451673319", "Fahrenheit 451", "Ray Bradbury", "Sci-Fi", 2),
        ("978-0345803481", "Fifty Shades of Grey", "E. L. James", "Romance", 2),
        ("978-0307949486", "Gone Girl", "Gillian Flynn", "Mystery", 3)
    ]

    for isbn, title, author, genre, copies in books_to_add:
        try:
            library.add_book(isbn, title, author, genre, copies)
            print(f"Added: {title} by {author} ({copies} copies)")
        except ValueError as e:
            print(f"Failed to add {title}: {e}")

    print_books(library)
    print_library_status(library)

    # Add members
    print_separator("3. ADDING MEMBERS")
    members_to_add = [
        ("M101", "Evelyn Moore", "evelyn.moore@email.com"),
        ("M102", "Liam Carter", "liam.carter@email.com"),
        ("M103", "Sophia Reyes", "sophia.reyes@email.com"),
        ("M104", "Noah Thompson", "noah.thompson@email.com")
    ]

    for member_id, name, email in members_to_add:
        try:
            library.add_member(member_id, name, email)
            print(f"Added member: {name} ({member_id})")
        except ValueError as e:
            print(f"Failed to add {name}: {e}")

    print_members(library)
    print_library_status(library)

    # Demonstrate borrowing books
    print_separator("4. BORROWING BOOKS")
    borrow_operations = [
        ("M101", "978-0143127741"),  # Evelyn borrows Atomic Habits
        ("M101", "978-0590353427"),  # Evelyn borrows Harry Potter
        ("M102", "978-1501127625"),  # Liam borrows The Alchemist
        ("M103", "978-0062316110"),  # Sophia borrows Sapiens
        ("M101", "978-1451673319"),  # Evelyn borrows Fahrenheit 451 (3rd book)
    ]

    for member_id, isbn in borrow_operations:
        try:
            library.borrow_book(member_id, isbn)
            book = library.books[isbn]
            member = next(m for m in library.members if m.member_id == member_id)
            print(f"{member.name} borrowed '{book.title}'")
        except ValueError as e:
            print(f"Failed to borrow: {e}")

    print_books(library, "Books After Borrowing")
    print_members(library, "Members After Borrowing")
    print_library_status(library)

    # Demonstrate borrowing limit
    print_separator("5. TESTING BORROWING LIMIT")
    try:
        library.borrow_book("M101", "978-0345803481")  # Evelyn tries to borrow 4th book
        print("Evelyn borrowed 4th book")
    except ValueError as e:
        print(f"Expected error: {e}")

    # Demonstrate book unavailability
    print_separator("6. TESTING BOOK UNAVAILABILITY")
    try:
        library.borrow_book("M102", "978-0143127741")  # Liam tries to borrow already borrowed book
        print("Liam borrowed already borrowed book")
    except ValueError as e:
        print(f"Expected error: {e}")

    # Demonstrate returning books
    print_separator("7. RETURNING BOOKS")
    return_operations = [
        ("M101", "978-0143127741"),  # Evelyn returns Atomic Habits
        ("M102", "978-1501127625"),  # Liam returns The Alchemist
    ]

    for member_id, isbn in return_operations:
        try:
            library.return_book(member_id, isbn)
            book = library.books[isbn]
            member = next(m for m in library.members if m.member_id == member_id)
            print(f"{member.name} returned '{book.title}'")
        except ValueError as e:
            print(f"Failed to return: {e}")

    print_books(library, "Books After Returning")
    print_members(library, "Members After Returning")
    print_library_status(library)

    # Demonstrate searching
    print_separator("8. SEARCHING BOOKS")
    search_queries = ["Habits", "Fiction", "Flynn", "Sci-Fi"]

    for query in search_queries:
        results = library.search_books(query)
        print(f"\n Search for '{query}':")
        if results:
            for book in results:
                print(f"   - {book.title} by {book.author} ({book.category})")
        else:
            print("   No books found")

    # Demonstrate updating
    print_separator("9. UPDATING BOOKS AND MEMBERS")

    # Update book
    try:
        library.update_book("978-0143127741", title="Atomic Habits: A Proven System for Success")
        print("Updated book title")
    except ValueError as e:
        print(f"Failed to update book: {e}")

    # Update member
    try:
        library.update_member("M101", email="evelyn.moore.new@email.com")
        print("Updated member email")
    except ValueError as e:
        print(f"Failed to update member: {e}")

    print_books(library, "Books After Update")
    print_members(library, "Members After Update")

    # Demonstrate deletion constraints
    print_separator("10. TESTING DELETION CONSTRAINTS")

    try:
        library.delete_book("978-0590353427")  # Harry Potter (still borrowed by Evelyn)
        print("Deleted borrowed book")
    except ValueError as e:
        print(f"Expected error: {e}")

    try:
        library.delete_member("M101")  # Evelyn still has borrowed books
        print("Deleted member with borrowed books")
    except ValueError as e:
        print(f"Expected error: {e}")

    # Return remaining books and delete successfully
    print_separator("11. SUCCESSFUL DELETIONS")

    try:
        library.return_book("M101", "978-0590353427")  # Harry Potter
        library.return_book("M101", "978-1451673319")  # Fahrenheit 451
        print("Evelyn returned all books")
    except ValueError as e:
        print(f"Failed to return books: {e}")

    try:
        library.delete_member("M101")
        print("Deleted Evelyn (no borrowed books)")
    except ValueError as e:
        print(f"Failed to delete Evelyn: {e}")

    try:
        library.delete_book("978-0345803481")  # Fifty Shades of Grey
        print("Deleted Fifty Shades of Grey (all copies available)")
    except ValueError as e:
        print(f"Failed to delete book: {e}")

    print_books(library, "Final Books")
    print_members(library, "Final Members")
    print_library_status(library)

    # Demonstrate error handling
    print_separator("12. ERROR HANDLING DEMONSTRATION")

    try:
        library.add_book("978-0143127741", "Duplicate Book", "Author", "Fiction", 1)
        print("Added duplicate ISBN")
    except ValueError as e:
        print(f"Expected error: {e}")

    try:
        library.add_book("978-9999999999", "Invalid Genre Book", "Author", "InvalidGenre", 1)
        print("Added invalid genre book")
    except ValueError as e:
        print(f"Expected error: {e}")

    try:
        library.add_member("M102", "Duplicate Member", "duplicate@email.com")
        print("Added duplicate member ID")
    except ValueError as e:
        print(f"Expected error: {e}")

    try:
        library.add_member("M999", "Invalid Email", "invalid-email")
        print("Added invalid email")
    except ValueError as e:
        print(f"Expected error: {e}")

    print_separator("DEMO COMPLETED")
    print("The Library Management System demo has been completed successfully!")
    print("All  features have been demonstrated:")
    print("   Adding ")
    print("   Borrowing and returning ")
    print("   Searching ")
    print("   Updating books and members")
    print("   Deleting with proper constraints")
    print("   Error handling and validation")
    print("\nThank you for using the Library Management System!")


if __name__ == "__main__":
    main()
