# 📚 Library Management System

A simple **Library Management System** built using **Python**. This is a menu-driven console application that allows users to manage books in a library. The project also uses **JSON** for permanent data storage, so all book records are saved even after the program is closed.

---

## ✨ Features

- ➕ Add a New Book
- 📖 View All Books
- 🔍 Search Book by Title
- 🔎 Search Book by ISBN
- ❌ Remove a Book
- 📥 Borrow a Book
- 📤 Return a Book
- 💾 Automatic Data Saving using JSON
- 🚫 Duplicate ISBN Validation
- 📂 Persistent Storage (Data remains after restarting the program)

---

## 🛠️ Technologies Used

- Python 3
- JSON (for data storage)

---

## 📁 Project Structure

```
Library-Management-System/
│
├── main.py
├── books.json
├── README.md
├── requirements.txt
├── .gitignore
└── screenshots/
    ├── menu.png
    ├── add_book.png
    ├── view_books.png
    ├── search_title.png
    ├── search_isbn.png
    ├── borrow_book.png
    ├── return_book.png
    └── duplicate_isbn.png
```

---

## 🚀 How to Run

1. Clone the repository

```bash
git clone https://github.com/your-username/Library-Management-System.git
```

2. Open the project folder

```bash
cd Library-Management-System
```

3. Run the program

```bash
python main.py
```

---

## 📸 Screenshots

### Main Menu

![Main Menu](screenshots/menu.png)

### Add Book

![Add Book](screenshots/add_book.png)

### View Books

![View Books](screenshots/view_books.png)

### Search by Title

![Search by Title](screenshots/search_book.png)

### Borrow Book

![Borrow Book](screenshots/borrow_book.png)

### Return Book

![Return Book](screenshots/return_book.png)

---

## 📌 Sample Book Data

```json
[{"title": "Python Crash Course", "author": "Eric Matthes", "isbn": "9781593279288", "quantity": 5}, 
{"title": "Automate the Boring Stuff with Python", "author": "Al Sweigart", "isbn": "9781593279929", "quantity": 4}, 
{"title": "Learning Python", "author": "Mark Lutz", "isbn": "9781449355739", "quantity": 3}, 
{"title": "Python for Data Analysis", "author": "Wes McKinney", "isbn": "9781098104030", "quantity": 6}, 
{"title": "Fluent Python", "author": "Luciano Ramalho", "isbn": "9781492056355", "quantity": 2}, 
{"title": "Python", "author": "Gudio Van Rossum", "isbn": "123456", "quantity": 10}, 
{"title": "Love Hypothesis", "author": "Ali Hazelwood", "isbn": "123456789", "quantity": 12}]
```

---

## 🎯 Future Improvements

- User Login System
- Book Categories
- Fine Calculation
- Issue Date & Return Date
- GUI using Tkinter
- Database Integration (MySQL/SQLite)
- Object-Oriented Programming (OOP) Version

---

## 👩‍💻 Author

**Anshika Saxena**

B.Tech CSD Student | Python Enthusiast | Aspiring AI Engineer

---

## ⭐ If you like this project

Give this repository a ⭐ on GitHub.