<div align="center">

# 🐍 Python Practice 2026

**A structured collection of Python exercises, mini-programs, and real-world projects built while learning Python from the ground up.**

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)
![License](https://img.shields.io/badge/License-MIT-yellow)

</div>

---

## 📖 About This Repository

This repository is a personal Python learning journey by **Muhammad Asif**. It documents the progression from absolute beginner concepts (printing, variables, strings) all the way through object-oriented programming, file handling, GUI applications, and practical utility projects.

The code is organized into thematic folders and standalone files so each topic can be studied and run independently.

---

## 📁 Repository Structure

```
Python_practice2026/
│
├── Practice_Python/          # Fundamentals — the very first steps
│   ├── Print.py              # print() basics
│   ├── String.py             # String operations
│   └── Variable.py           # Variables and arithmetic
│
├── Projects/                 # Standalone mini-projects
│   ├── Calculator.py         # 3-number arithmetic calculator
│   ├── Advance_Calculator.py # Password generator (+ commented advanced calc)
│   ├── Calender.py           # Monthly calendar display
│   ├── Faker.py              # Fake data / dummy profile generator
│   ├── Qr Code.py            # QR code image generator
│   ├── To Do List.py         # To-do list using Python lists
│   └── Turtle.py             # Turtle graphics — drawing stars
│
├── Numpy/
│   └── Array - 1.ipynb       # NumPy arrays — Jupyter notebook
│
├── File Handling.ipynb        # File read/write — Jupyter notebook
├── Print.py                   # Extended print & arithmetic practice
├── String.py                  # Python string module exploration
├── List.py                    # List creation and operations
├── Classes.py                 # OOP — Student class demo
├── Phonebook.py               # Dictionary-based phonebook lookup
├── tryCatch.py                # try / except error handling
├── blur.py                    # Image blurring with Pillow
├── note_taking_app.py         # Full GUI note-taking app (Tkinter)
├── pdf_merger.py              # GUI PDF merger with page selection (Tkinter)
└── Think Python.pdf           # Reference book
```

---

## 🗂️ Topics Covered

| Topic | File(s) | Description |
|---|---|---|
| **Print & Output** | `Practice_Python/Print.py`, `Print.py` | `print()`, f-strings, multi-line output |
| **Variables & Data Types** | `Practice_Python/Variable.py` | Integers, strings, arithmetic |
| **Strings** | `Practice_Python/String.py`, `String.py` | String module — uppercase, lowercase, digits, printable chars |
| **Lists** | `List.py`, `Projects/To Do List.py` | List creation, `.append()`, indexing |
| **Dictionaries** | `Phonebook.py` | Dict-based contact lookup |
| **OOP / Classes** | `Classes.py` | Class definition, `__init__`, attributes, instances |
| **Error Handling** | `tryCatch.py` | `try` / `except` blocks with `ValueError` |
| **File Handling** | `File Handling.ipynb` | Reading and writing files (Jupyter) |
| **NumPy Arrays** | `Numpy/Array - 1.ipynb` | Array creation and operations (Jupyter) |
| **Image Processing** | `blur.py` | Box blur filter with Pillow |
| **GUI Development** | `note_taking_app.py`, `pdf_merger.py` | Full desktop apps with Tkinter |
| **Turtle Graphics** | `Projects/Turtle.py` | Drawing shapes with the turtle module |

---

## 🚀 Projects

### 🧮 Calculator (`Projects/Calculator.py`)
A command-line calculator that accepts **three numbers** and performs addition, subtraction, multiplication, or division. Includes input validation and division-by-zero protection.

```
Select operation:
1. Addition  2. Subtraction  3. Multiplication  4. Division
Enter your choice: 1
Enter first number: 10
Enter second number: 5
Enter third number: 2
The result is: 17.0
```

---

### 🔑 Password Generator (`Projects/Advance_Calculator.py`)
Generates a random **8-character password** using letters, digits, and special characters from Python's `string` module and `random`.

```
your password: aB#3kZ!9
```

---

### 📅 Calendar (`Projects/Calender.py`)
Displays a formatted monthly calendar for any given year and month using Python's built-in `calendar` module.

---

### 🎭 Fake Data Generator (`Projects/Faker.py`)
Uses the [`Faker`](https://faker.readthedocs.io/) library to generate realistic dummy profiles — name, address, city, country, phone, email, job, company, URL, and currency.

---

### 📷 QR Code Generator (`Projects/Qr Code.py`)
Generates a QR code image (`.png`) for any URL using the `qrcode` library and saves it to disk.

**Output:** `Qr.png`

---

### 🐢 Turtle Graphics (`Projects/Turtle.py`)
Draws two five-pointed stars on screen using Python's built-in `turtle` module.

---

### 📝 Smart Notes App (`note_taking_app.py`)
A full-featured **desktop note-taking application** built with Tkinter.

**Features:**
- Create, save, and delete notes
- Rich text formatting: **Bold**, *Italic*, Underline
- Adjustable font size
- Notes are persisted to `notes/notes.json` with automatic backup/recovery
- Modern Windows 11–inspired UI theme

---

### 📄 PDF Merger (`pdf_merger.py`)
A **GUI application** for merging multiple PDF files with fine-grained page selection.

**Features:**
- Add / remove / clear PDF files via file dialogs
- Select specific page ranges per PDF (e.g. `1-3,5,7-9`)
- Merge and save the result as a new PDF
- Built with Tkinter + [PyPDF2](https://pypdf2.readthedocs.io/)

**Screenshot:**

![PDF Merger](PDF_Marger.png)

---

## 🛠️ Requirements & Installation

### Prerequisites
- Python 3.10 or higher (developed on Python 3.13)

### Install Dependencies

```bash
pip install pillow qrcode faker pypdf2
```

| Library | Used In | Purpose |
|---|---|---|
| `Pillow` | `blur.py` | Image processing |
| `qrcode` | `Projects/Qr Code.py` | QR code generation |
| `Faker` | `Projects/Faker.py` | Fake data generation |
| `PyPDF2` | `pdf_merger.py` | PDF manipulation |
| `tkinter` | `note_taking_app.py`, `pdf_merger.py` | GUI (ships with Python) |
| `numpy` | `Numpy/Array - 1.ipynb` | Numerical arrays |

---

## ▶️ Running the Code

**Command-line scripts:**
```bash
python Print.py
python List.py
python Classes.py
python tryCatch.py
python Projects/Calculator.py
```

**GUI applications:**
```bash
python note_taking_app.py
python pdf_merger.py
```

**Jupyter Notebooks:**
```bash
jupyter notebook "File Handling.ipynb"
jupyter notebook "Numpy/Array - 1.ipynb"
```

---

## 👤 Author

**Muhammad Asif**

- GitHub: [@muhammad-asif10](https://github.com/muhammad-asif10)

---

## 📚 Reference

- [Think Python (included)](Think%20Python.pdf) — *How to Think Like a Computer Scientist* by Allen B. Downey

---

## 📝 License

This project is open-source and available under the [MIT License](https://opensource.org/licenses/MIT).
