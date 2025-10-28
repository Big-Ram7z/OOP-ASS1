"""
Library Management System - Core Functionalities
================================================

This module defines the primary classes that handle the internal logic
of the Library Management System:
- Book: Represents each book and its availability details.
- Member: Represents a registered library user.
- Library: Central class responsible for managing books, members,
  and all related operations (add, update, delete, search, borrow, return).

"""

import re
from typing import Dict, List, Optional


class Book:
    """
    Represents a single book within the library.

    Attributes:
        isbn (str): Unique ISBN of the book.
        title (str): Title of the book.
        author (str): Author of the book.
        category (str): Genre or classification.
        total_copies (int): Total copies owned by the library.
        available_copies (int): Copies currently available for borrowing.
    """

    def __init__(self, isbn: str, title: str, author: str, category: str, total_copies: int):
        if total_copies <= 0:
            raise ValueError("Total copies must be greater than zero.")

        self.isbn = isbn
        self.title = title
        self.author = author
        self.category = category
        self.total_copies = total_copies
        self.available_copies = total_copies

    def __str__(self) -> str:
        """Readable text form of the book."""
        return (f"Book(ISBN: {self.isbn}, Title: {self.title}, Author: {self.author}, "
                f"Category: {self.category}, Available: {self.available_copies}/{self.total_copies})")

    def __repr__(self) -> str:
        """Detailed developer-friendly view of the book."""
        return self.__str__()


class Member:
    """
    Represents a registered library member.

    Attributes:
        member_id (str): Unique member identification number.
        name (str): Full name of the member.
        email (str): Member’s email address.
        borrowed_books (List[str]): List of ISBNs representing borrowed books.
    """

    def __init__(self, member_id: str, name: str, email: str):
        if not self.is_email_valid(email):
            raise ValueError("Invalid email format provided.")

        self.member_id = member_id
        self.name = name
        self.email = email
        self.borrowed_books: List[str] = []

    @staticmethod
    def is_email_valid(email: str) -> bool:
        """Validate email format using a regular expression."""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    def __str__(self) -> str:
        """Readable text form of the member."""
        return (f"Member(ID: {self.member_id}, Name: {self.name}, "
                f"Email: {self.email}, Borrowed: {len(self.borrowed_books)} books)")

    def __repr__(self) -> str:
        """Developer-friendly representation of the member."""
        return self.__str__()


class Library:
    """
    Core management class that oversees books, members, and operations.

    Attributes:
        books (Dict[str, Book]): Maps ISBNs to Book instances.
        members (List[Member]): List of all registered members.
        categories (Tuple[str, ...]): Acceptable book genres.
    """

    def __init__(self):
        self.books: Dict[str, Book] = {}
        self.members: List[Member] = []
        self.categories = (
            "Fiction", "Non-Fiction", "Sci-Fi", "Mystery",
            "Biography", "Romance", "Thriller", "History"
        )

    # -------------------------- Book Operations -------------------------- #

    def add_book(self, isbn: str, title: str, author: str, category: str, total_copies: int) -> bool:
        """
        Add a book to the library collection.

        Raises:
            ValueError: If ISBN already exists or category is invalid.
        """
        if isbn in self.books:
            raise ValueError(f"Book with ISBN {isbn} already exists.")

        if category not in self.categories:
            raise ValueError(f"Invalid category. Choose from: {', '.join(self.categories)}")

        book = Book(isbn, title, author, category, total_copies)
        self.books[isbn] = book
        return True

    def update_book(self, isbn: str, **updates) -> bool:
        """
        Modify details of an existing book.

        Keyword Args:
            title (str): New title.
            author (str): New author name.
            category (str): New genre/category.
            total_copies (int): Updated total copies.
        """
        if isbn not in self.books:
            raise ValueError(f"No book found with ISBN {isbn}.")

        book = self.books[isbn]

        if 'title' in updates:
            book.title = updates['title']

        if 'author' in updates:
            book.author = updates['author']

        if 'category' in updates:
            if updates['category'] not in self.categories:
                raise ValueError(f"Invalid category. Valid options: {', '.join(self.categories)}")
            book.category = updates['category']

        if 'total_copies' in updates:
            new_total = updates['total_copies']
            if new_total <= 0:
                raise ValueError("Total copies must be a positive integer.")

            borrowed = book.total_copies - book.available_copies
            if new_total < borrowed:
                raise ValueError(f"Cannot reduce total copies below borrowed count ({borrowed}).")

            book.total_copies = new_total
            book.available_copies = new_total - borrowed

        return True

    def delete_book(self, isbn: str) -> bool:
        """Remove a book from the library, if not currently borrowed."""
        if isbn not in self.books:
            raise ValueError(f"No book found with ISBN {isbn}.")

        book = self.books[isbn]
        if book.available_copies != book.total_copies:
            raise ValueError(f"Cannot delete book {isbn} - copies still borrowed.")

        del self.books[isbn]
        return True

    def search_books(self, keyword: str) -> List[Book]:
        """Find books by title or author (case-insensitive search)."""
        query = keyword.lower()
        return [
            book for book in self.books.values()
            if query in book.title.lower() or query in book.author.lower()
        ]

    # -------------------------- Member Operations -------------------------- #

    def add_member(self, member_id: str, name: str, email: str) -> bool:
        """Register a new library member."""
        if any(m.member_id == member_id for m in self.members):
            raise ValueError(f"Member ID {member_id} already exists.")

        member = Member(member_id, name, email)
        self.members.append(member)
        return True

    def update_member(self, member_id: str, **updates) -> bool:
        """Edit existing member information."""
        member = self._find_member(member_id)
        if not member:
            raise ValueError(f"No member found with ID {member_id}.")

        if 'name' in updates:
            member.name = updates['name']

        if 'email' in updates:
            if not member.is_email_valid(updates['email']):
                raise ValueError("Invalid email format.")
            member.email = updates['email']

        return True

    def delete_member(self, member_id: str) -> bool:
        """Remove a member record if they have no borrowed books."""
        member = self._find_member(member_id)
        if not member:
            raise ValueError(f"No member found with ID {member_id}.")

        if member.borrowed_books:
            raise ValueError(f"Cannot delete member {member_id} - outstanding borrowed books exist.")

        self.members.remove(member)
        return True

    # -------------------------- Borrow & Return -------------------------- #

    def borrow_book(self, member_id: str, isbn: str) -> bool:
        """Allow a member to borrow a book if eligible."""
        member = self._find_member(member_id)
        if not member:
            raise ValueError(f"Member {member_id} not found.")

        if isbn not in self.books:
            raise ValueError(f"Book with ISBN {isbn} does not exist.")

        book = self.books[isbn]

        if len(member.borrowed_books) >= 3:
            raise ValueError("Borrowing limit reached (3 books).")

        if book.available_copies <= 0:
            raise ValueError(f"No copies of {isbn} currently available.")

        if isbn in member.borrowed_books:
            raise ValueError(f"Member already borrowed this book ({isbn}).")

        member.borrowed_books.append(isbn)
        book.available_copies -= 1
        return True

    def return_book(self, member_id: str, isbn: str) -> bool:
        """Process the return of a borrowed book."""
        member = self._find_member(member_id)
        if not member:
            raise ValueError(f"Member {member_id} not found.")

        if isbn not in self.books:
            raise ValueError(f"Book with ISBN {isbn} does not exist.")

        if isbn not in member.borrowed_books:
            raise ValueError(f"Book {isbn} not borrowed by member {member_id}.")

        member.borrowed_books.remove(isbn)
        self.books[isbn].available_copies += 1
        return True

    # -------------------------- Utility Methods -------------------------- #

    def _find_member(self, member_id: str) -> Optional[Member]:
        """Locate a member object by their ID."""
        for m in self.members:
            if m.member_id == member_id:
                return m
        return None

    def get_library_status(self) -> Dict[str, int]:
        """Summarize overall library statistics."""
        total_books = len(self.books)
        total_members = len(self.members)
        total_copies = sum(b.total_copies for b in self.books.values())
        available = sum(b.available_copies for b in self.books.values())
        borrowed = total_copies - available

        return {
            "total_books": total_books,
            "total_members": total_members,
            "total_copies": total_copies,
            "available_copies": available,
            "borrowed_copies": borrowed
        }

    def list_books(self) -> List[Book]:
        """Retrieve all books in the system."""
        return list(self.books.values())

    def list_members(self) -> List[Member]:
        """Retrieve all registered members."""
        return self.members.copy()
