"""
Library Management System - Unit Tests
======================================

This module performs a full suite of unit tests for the Library Management System.
It uses assert statements to confirm the accuracy of every function and edge case.

Author: Library Management System
Date: 2025
"""

from operations import Library, Book, Member


def test_add_book_valid_genre():
    """Test 1: Add a book with a valid genre."""
    print("Running Test 1: Add book with valid genre...")
    library = Library()

    # Add a book with a recognized genre
    result = library.add_book("978-8901234567", "The Dawn Code", "Eleanor Watts", "Fiction", 3)
    assert result is True, "Book should be successfully added"
    assert "978-8901234567" in library.books, "Book entry must exist in the library"
    assert library.books["978-8901234567"].title == "The Dawn Code", "Book title should match"
    assert library.books["978-8901234567"].available_copies == 3, "Available copies should equal total"

    print("✅ Test 1 PASSED: Valid genre book added successfully.")


def test_add_book_invalid_genre():
    """Test 2: Add a book with an invalid genre (should raise an error)."""
    print("Running Test 2: Add book with invalid genre...")
    library = Library()

    try:
        library.add_book("978-8901234567", "The Dawn Code", "Eleanor Watts", "SciFantastico", 2)
        assert False, "Expected ValueError for invalid genre"
    except ValueError as e:
        assert "Invalid genre" in str(e), "Error message should specify invalid genre"
        assert "978-8901234567" not in library.books, "Book should not be saved"

    print("✅ Test 2 PASSED: Invalid genre properly rejected.")


def test_borrow_book_successfully():
    """Test 3: Successfully borrow a book."""
    print("Running Test 3: Borrow book successfully...")
    library = Library()

    library.add_book("978-7777777777", "Digital Echoes", "Simon Hurst", "Fiction", 2)
    library.add_member("M101", "Amara Jones", "amara@mail.com")

    result = library.borrow_book("M101", "978-7777777777")
    assert result is True, "Borrow should complete successfully"

    book = library.books["978-7777777777"]
    member = library.members[0]
    assert book.available_copies == 1, "Available copies should drop by one"
    assert "978-7777777777" in member.borrowed_books, "Book should appear in borrowed list"

    print("✅ Test 3 PASSED: Book borrowed successfully.")


def test_borrow_more_than_3_books():
    """Test 4: Borrowing more than 3 books should not be allowed."""
    print("Running Test 4: Borrow more than 3 books...")
    library = Library()

    library.add_member("M202", "Leo Burns", "leo@librarymail.com")
    library.add_book("978-1010101010", "Shattered Light", "Kira Hall", "Fiction", 1)
    library.add_book("978-2020202020", "Iron Skies", "Dev Patel", "Fiction", 1)
    library.add_book("978-3030303030", "Echo Valley", "Anna Reid", "Fiction", 1)
    library.add_book("978-4040404040", "Frozen Flame", "Owen Gray", "Fiction", 1)

    library.borrow_book("M202", "978-1010101010")
    library.borrow_book("M202", "978-2020202020")
    library.borrow_book("M202", "978-3030303030")

    try:
        library.borrow_book("M202", "978-4040404040")
        assert False, "Expected ValueError for exceeding borrowing limit"
    except ValueError as e:
        assert "maximum borrowing limit" in str(e), "Error should reference borrowing limit"
        assert len(library.members[0].borrowed_books) == 3, "Should only have 3 borrowed books"

    print("✅ Test 4 PASSED: Borrowing limit enforced.")


def test_delete_book_that_is_borrowed():
    """Test 5: Attempting to delete a borrowed book should fail."""
    print("Running Test 5: Delete borrowed book...")
    library = Library()

    library.add_book("978-5050505050", "Whispered Horizon", "Irene Fields", "Fiction", 2)
    library.add_member("M303", "Kofi Mensah", "kofi@mail.com")
    library.borrow_book("M303", "978-5050505050")

    try:
        library.delete_book("978-5050505050")
        assert False, "Expected ValueError for deleting a borrowed book"
    except ValueError as e:
        assert "currently borrowed" in str(e), "Error message should mention borrowed status"

    print("✅ Test 5 PASSED: Cannot delete borrowed book.")


def test_return_book_and_verify_availability():
    """Test 6: Returning a borrowed book restores availability."""
    print("Running Test 6: Return book and verify availability...")
    library = Library()

    library.add_book("978-6060606060", "Hidden Spectrum", "Lena Ward", "Fiction", 3)
    library.add_member("M404", "Rashid Conteh", "rashid@mail.com")
    library.borrow_book("M404", "978-6060606060")

    book = library.books["978-6060606060"]
    member = library.members[0]
    assert book.available_copies == 2, "Available copies should reduce to 2"

    result = library.return_book("M404", "978-6060606060")
    assert result is True, "Return should be successful"
    assert book.available_copies == 3, "Availability should reset"
    assert "978-6060606060" not in member.borrowed_books, "Book should be removed from borrowed list"

    print("✅ Test 6 PASSED: Return operation successful and verified.")


def test_add_member_duplicate_id():
    """Test 7: Adding a member with a duplicate ID should raise an error."""
    print("Running Test 7: Add duplicate member...")
    library = Library()

    library.add_member("M505", "Nora Kim", "nora@mail.com")

    try:
        library.add_member("M505", "Derrick Lee", "derrick@mail.com")
        assert False, "Expected ValueError for duplicate ID"
    except ValueError as e:
        assert "already exists" in str(e), "Error should indicate member duplication"

    print("✅ Test 7 PASSED: Duplicate member ID rejected.")


def test_search_books():
    """Test 8: Search books by title, author, and partial keywords."""
    print("Running Test 8: Search books...")
    library = Library()

    library.add_book("978-1111111111", "Learning Python", "Dana Cruz", "Non-Fiction", 1)
    library.add_book("978-2222222222", "Java Foundations", "Victor Tan", "Non-Fiction", 1)
    library.add_book("978-3333333333", "Python Mastery", "Dana Cruz", "Non-Fiction", 1)
    library.add_book("978-4444444444", "Tales of the Void", "Tina Mensah", "Fiction", 1)

    python_books = library.search_books("Python")
    assert len(python_books) == 2, "Should find 2 Python-related books"

    author_books = library.search_books("Dana Cruz")
    assert len(author_books) == 2, "Should find books by Dana Cruz"

    partial_search = library.search_books("Java")
    assert len(partial_search) == 1, "Should find 1 Java book"

    no_results = library.search_books("Nonexistent Title")
    assert len(no_results) == 0, "Should return empty list for no match"

    print("✅ Test 8 PASSED: Book search feature works correctly.")


def test_update_operations():
    """Test 9: Updating book and member information."""
    print("Running Test 9: Update operations...")
    library = Library()

    library.add_book("978-5555555555", "Old Pathways", "Rita Gomez", "Fiction", 2)
    library.add_member("M606", "Old Name", "old@mail.com")

    library.update_book("978-5555555555", title="New Pathways", author="Rita Gomez Jr.")
    book = library.books["978-5555555555"]
    assert book.title == "New Pathways", "Book title should be updated"

    library.update_member("M606", name="New Name", email="new@mail.com")
    member = library.members[0]
    assert member.name == "New Name", "Member name should be updated"

    print("✅ Test 9 PASSED: Update functionality verified.")


def test_delete_member_with_borrowed_books():
    """Test 10: Member deletion restricted if they have borrowed books."""
    print("Running Test 10: Delete member with borrowed books...")
    library = Library()

    library.add_book("978-6666666666", "Winds of Truth", "Ella Kaye", "Fiction", 1)
    library.add_member("M707", "Samuel Perry", "samuel@mail.com")
    library.borrow_book("M707", "978-6666666666")

    try:
        library.delete_member("M707")
        assert False, "Expected ValueError for deleting active borrower"
    except ValueError as e:
        assert "borrowed books" in str(e), "Error should mention borrowed books"

    library.return_book("M707", "978-6666666666")
    library.delete_member("M707")
    assert len(library.members) == 0, "Member should be removed after returning books"

    print("✅ Test 10 PASSED: Member deletion constraints enforced.")


def run_all_tests():
    """Run all tests for the Library Management System."""
    print("🧪 Initiating Library Management System Tests")
    print("=" * 60)

    tests = [
        test_add_book_valid_genre,
        test_add_book_invalid_genre,
        test_borrow_book_successfully,
        test_borrow_more_than_3_books,
        test_delete_book_that_is_borrowed,
        test_return_book_and_verify_availability,
        test_add_member_duplicate_id,
        test_search_books,
        test_update_operations,
        test_delete_member_with_borrowed_books
    ]

    passed, failed = 0, 0

    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"❌ {test.__name__} FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"❌ {test.__name__} ERROR: {e}")
            failed += 1

    print("\n" + "=" * 60)
    print(f"📊 Test Summary: {passed} passed, {failed} failed")

    if failed == 0:
        print("🎉 All tests passed! The Library Management System functions as expected.")
    else:
        print("⚠️ Some tests failed. Please review implementation details.")

    return failed == 0


if __name__ == "__main__":
    run_all_tests()