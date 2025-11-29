# House Rental Management System

A simple command-line based house rental management system written in Python.  
This project demonstrates Python fundamentals including data classes, modular programming, user input handling, and OOP design.  
It is suitable as a practice project or a portfolio piece for beginners transitioning into software development.

---

## 🚀 Features

- Add a new house listing  
- Search for a house by ID  
- Delete a house record  
- Update existing house information  
- Display all house listings in a table format  
- Exit the system with confirmation  

All inputs are interactive and validated.

---

## 📁 Project Structure
```
house_rent_system/
├── main.py # Program entry point and main menu loop
├── house_manager.py # Core business logic (HouseManager class)
├── models.py # Data model for House using @dataclass
├── my_tools.py # Utility functions for input handling
└── README.md # Project documentation
```
---

## 🧰 Requirements

- Python **3.9+**  
- No third-party libraries required  
- Works in any terminal (Windows, macOS, Linux)

---

## ▶️ How to Run

Open a terminal in the project directory and run:

```bash
python main.py
```
On Windows you may use:
```
py main.py

```
You should see the interactive menu:
```
========= House Rental System =========
1 Add    House
2 Find   House
3 Delete House
4 Update House
5 List   Houses
6 Exit

```
---
## **🛠 Technologies Used**

- Python (dataclasses, typing, modular design)  
- Object-Oriented Programming (OOP)  
- Command-line UI  

---
## **📌 Future Improvements**

You can extend the project with:

- JSON or CSV storage (persistent data)  
- Search by owner name, phone, or rental range  
- Sorting houses by rent or ID  
- GUI version using Tkinter or PyQt  
- Web version using Flask / Django  




