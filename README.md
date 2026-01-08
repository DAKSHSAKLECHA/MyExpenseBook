# Personal Expense Monitor

Personal Expense Monitor is a **Python-based console application** that helps users record, manage, and analyze their daily expenses.  
The project is built using **core Python concepts** and focuses on file handling and logical data processing.

---

## Features

- Add daily expenses with category and notes  
- View all recorded expenses  
- Update existing expense records  
- Delete expense records  
- View today's total expense  
- View month-wise expense summary  
- View year-wise expense summary  

---

## Technologies Used

- Python (Core)
- File Handling
- Datetime Module

---

## Project Structure

```

Personal-Expense-Monitor/
│
├── expense_monitor.py   # Main application file
├── expenses.txt         # Stores expense data (auto-generated)
└── README.md

````

---

## How the Application Works

1. User selects an option from the menu  
2. Expense data is stored in a text file for persistence  
3. File handling is used to read, update, and delete records  
4. Expenses are filtered using date logic for daily, monthly, and yearly analysis  

---

## How to Run the Project

### Step 1: Clone the repository
```bash
git clone https://github.com/DAKSHSAKLECHA/MyExpenseBook.git
cd MyExpenseBook
````

### Step 2: Run the application

```bash
python expense_monitor.py
```

---

## Sample Menu

```
===== Personal Expense Monitor =====
1. Add Expense
2. View Expenses
3. Update Expense
4. Delete Expense
5. Today's Expense
6. Monthly Expense
7. Yearly Expense
8. Exit
```

---

## Future Improvements

* Add database support (SQLite / MySQL)
* Convert into a web application using Flask
* Add user authentication
* Export data to CSV or Excel
* Add graphical charts for expense analysis

---

## Learning Outcomes

* Practical use of file handling in Python
* Implementation of CRUD operations
* Working with dates and conditional logic
* Building a real-world console application

---

## Author

**Daksh Saklecha**

* GitHub: [https://github.com/DAKSHSAKLECHA](https://github.com/DAKSHSAKLECHA)
* LinkedIn: [https://www.linkedin.com/in/dakshsaklecha/](https://www.linkedin.com/in/dakshsaklecha/)

---

## License

This project is open-source and available for learning and educational purposes.

```
