


---

# 📚 Library Management System

A Python-based application that simulates a real-world library workflow — from adding books and registering members to borrowing, returning, searching, updating, and deleting records.  

Built with clean **OOP design**, modular structure, and strong validation logic.

---

## 🏗️ Project Layout

Library-Management-System/ │ ├── operations.py       # Core functionality (Book, Member, Library classes) ├── demo.py             # Step-by-step demo of all features ├── test.py             # Unit tests for main operations ├── UML_Diagram.png     # Visual UML representation └── README.md           # Documentation

---

## ⚙️ Core Components

### **Book**
Manages all information related to books.

| Attribute | Description |
|------------|-------------|
| `isbn` | Unique identifier for each book |
| `title` | Book title |
| `author` | Author of the book |
| `category` | Genre/category of the book |
| `total_copies` | Number of total copies |
| `available_copies` | Number of copies available for borrowing |

**Key Methods**
- `add_copy()` / `remove_copy()`
- `update_details()`
- `__str__()` / `__repr__()`

---

### **Member**
Represents a library member and their interactions.

| Attribute | Description |
|------------|-------------|
| `member_id` | Unique identifier for the member |
| `name` | Full name of the member |
| `email` | Contact email |
| `borrowed_books` | List of borrowed book ISBNs |

**Key Methods**
- `borrow_book()` / `return_book()`
- `__str__()` / `__repr__()`

---

### **Library**
Central controller managing all library operations.

| Attribute | Description |
|------------|-------------|
| `books` | Dictionary of all `Book` objects (ISBN → Book) |
| `members` | List of registered `Member` objects |
| `categories` | Tuple of accepted genres |

**Key Methods**
- `add_book()`, `delete_book()`
- `add_member()`, `delete_member()`
- `borrow_book()`, `return_book()`
- `search_books()`
- `update_book()`, `update_member()`
- `get_library_status()`

---

## 🚀 Running the Demo

Run the demo file to see all system capabilities in sequence:

```bash
python demo.py

The demo will:

1. Create a new library instance


2. Add books and members


3. Borrow and return books


4. Search by title, author, or category


5. Update book/member info


6. Test borrowing limits and deletion rules


7. Display all error handling scenarios




---

🧪 Testing

Run all unit tests to confirm system reliability:

python -m unittest test.py

Tests cover:

Data consistency

Validation and constraints

Borrowing and return logic

Update and deletion behaviors



---

💡 Design Highlights

Dictionaries → Fast access to books and members using unique keys (ISBN, ID)

Lists → Store borrowed books and maintain sequence order

Tuples → Fixed set of valid categories (immutable for safety)

OOP Principles → Encapsulation, modularity, and clean class relationships



---

🧩 UML Diagram

See UML_Diagram.png for a visual overview of class structure and relationships.


---

🛠️ Tech Stack

Language: Python 3.x

Libraries: Standard Python libraries only (no external dependencies)

Testing: Built-in unittest



---

🏁 Summary

This Library Management System demonstrates a complete, functional, and extensible backend design suitable for small-scale library operations or as a foundation for larger database-driven systems.


---

Author: Library Management System Team
Version: 1.0.0
Year: 2025

---
