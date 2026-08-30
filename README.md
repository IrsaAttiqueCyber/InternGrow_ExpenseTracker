# Personal Expense Tracker (GUI Application) — Task 5

A desktop-based **Personal Expense Tracker** application developed in Python as part of the **InternGrow** Python Programming Internship.

---

## 📌 Project Overview

The **Personal Expense Tracker** is a feature-rich GUI desktop application built to demonstrate modern UI design, secure local database management, dynamic data visualization, and automated financial report generation.

It features multi-user authentication with **SQLite3**, full CRUD management for daily expenses, real-time interactive spending analytics powered by **Matplotlib**, and dynamic exports to both **Excel** spreadsheets and **PDF** financial statements.

---

## ✨ Features

- **🔒 Secure User Authentication:** Multi-user registration and login system backed by SQLite3.
- **📝 Complete Expense Management (CRUD):** Add, view, search, filter, and delete expense entries.
- **🎨 Modern Dark UI:** Aesthetic, responsive dashboard crafted using **CustomTkinter** and styled `ttk.Treeview`.
- **📊 Interactive Data Analytics:** Real-time, color-coded pie chart visualization generated via **Matplotlib** (`FigureCanvasTkAgg`).
- **📄 Automated PDF Reporting:** Produces formatted financial summary statements (`.pdf`) using **ReportLab**.
- **📈 Excel Data Export:** One-click export of structured expense records to **Excel (`.xlsx`)** using **Pandas** and **openpyxl**.
- **🗺️ Absolute Path Resolution:** Dynamic path resolution ensuring seamless execution across all working directories.

---

## 🛠️ Technologies Used

- **Python 3.x**
- **CustomTkinter & Tkinter (`ttk.Treeview`)** *(Modern Graphical User Interface)*
- **SQLite3** *(Relational Database Management System)*
- **Matplotlib** *(Interactive Data Analytics & Charts)*
- **Pandas & openpyxl** *(Data Manipulation & Excel Exporting)*
- **ReportLab** *(Automated PDF Generation)*

---

## 📂 Project Structure

```text
expense-tracker_task5/
│
├── expense_tracker.db
├── pycache/
│   ├── db_manager.cpython-313.pyc
│   └── expense_tracker.db
├── exports/
│   ├── expense_report.pdf
│   └── expense_data.xlsx
├── expnense_tracker.py
├── db_manager.py
└── README.md
```

### File Breakdown

- **expnense_tracker.py** — Main Python script containing the GUI layout, database CRUD operations, authentication logic, chart rendering, and report export engines.
- **database/** — Directory containing the SQLite database storing user credentials and expense records.
- **exports/** — Output directory where generated PDF statements and Excel sheets are automatically saved.
- **requirements.txt** — Text file specifying all external Python package dependencies.
- **README.md** — Comprehensive project documentation, feature specifications, installation, and usage guide.

---

## 📊 Application Feature Matrix

| Feature | Primary Module / Library | Output / Key Action |
|---|---|---|
| Authentication System | sqlite3 | Secure User Login & Signup Validation |
| Dashboard Interface | customtkinter | Responsive Dark-Mode GUI Layout |
| Data Grid Display | tkinter.ttk.Treeview | Filterable & Searchable Expense Table |
| Visual Analytics | matplotlib / FigureCanvasTkAgg | Embedded Dynamic Spending Pie Chart |
| Excel Exporting | pandas / openpyxl | Structured .xlsx Spreadsheet Generation |
| PDF Reporting | reportlab | Formatted .pdf Financial Statement |

---

## ▶️ How to Run

**1. Install Python**
Make sure Python 3.x is installed on your system.

**2. Clone the Repository**
```bash
git clone https://github.com/IrsaAttiqueCyber/expense-tracker_task5.git
```

**3. Open the Project Folder**
```bash
cd expense-tracker_task5
```

**4. Install Dependencies**
```bash
pip install customtkinter pandas matplotlib reportlab openpyxl
```

**5. Run the Application**
```bash
python expnense_tracker.py
```

---

## 🖥️ System Pipeline

The application operates sequentially through the following application workflow:

1. **System Launch & Database Initialization:** Automatically checks/creates the SQLite tables (`users` and `expenses`).
2. **User Authentication:** Prompts user for login or registration with input validation.
3. **Dashboard Load:** Renders total spending summary, data table (Treeview), and recent transaction logs.
4. **Interactive Operations:** Enables adding, searching, or deleting expense records in real-time.
5. **Analytics Rendering:** Calculates category-wise totals and embeds a dynamic Matplotlib pie chart.
6. **Data Exporting:** Converts active user records into downloadable `.xlsx` and `.pdf` files.

---

## 🔐 Error Handling & Safety

The application validates and manages:

- **Authentication Integrity:** Prevents duplicate username registrations and blank credential inputs.
- **Data Input Validation:** Ensures numeric formatting for transaction amounts and valid date entries.
- **Database Concurrency:** Safely opens and closes SQLite database connections to prevent data corruption.
- **Path Resilience:** Dynamic path handling ensures database and export folders are created safely relative to the application path.

---

## 💾 Database Schema Overview

System data is structured inside `expense_tracker.db`:

```text
TABLE: users
├── id (INTEGER PRIMARY KEY)
├── username (TEXT UNIQUE)
└── password (TEXT)

TABLE: expenses
├── id (INTEGER PRIMARY KEY)
├── user_id (INTEGER FOREIGN KEY)
├── title (TEXT)
├── amount (REAL)
├── category (TEXT)
└── date (TEXT)
```

---

## 🚀 Future Improvements

- Cloud database synchronization (e.g., PostgreSQL / Firebase).
- Monthly budget threshold alerts and warning notifications.
- Multi-currency support with automatic live exchange rates.
- Dark/Light mode theme toggle option.

---

## 🎓 Internship

This project was developed as **Task 5 — Personal Expense Tracker** for the **InternGrow Python Programming Internship**.

## 👩‍💻 Author

**Irsa Attique**
Cybersecurity Undergraduate
