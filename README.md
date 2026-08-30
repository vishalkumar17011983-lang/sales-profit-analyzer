# 📊 Sales & Profit Analyzer

A Python-based **Sales & Profit Analyzer** designed to record sales and expenses and provide useful business insights through sales, product, and monthly analysis.

This project uses **CSV files** for storing data, so no database is required.

## ✨ Features

- 🛒 Add sales
- 📋 View all sales
- 🔎 Search sales by product or category
- ✏️ Update sales records
- 🗑️ Delete sales records
- 💸 Add expenses
- 📑 View expenses
- 📊 Sales analysis
- 📦 Product-wise analysis
- 📅 Monthly sales analysis
- 💰 Calculate revenue, cost, and profit
- 📈 Calculate gross and net profit margins
- 💾 Permanent data storage using CSV files
- ⚠️ Basic input validation and error handling

## 🛠️ Technologies Used

- **Python 3**
- **CSV**
- **OS**

No external database or framework is required.

## 📁 Project Structure

```text
Sales_Profit_Analyzer/
│
├── main.py
├── sales.csv
├── expenses.csv
└── README.md
```

### Files

| File           | Description            |
| -------------- | ---------------------- |
| `main.py`      | Main Python program    |
| `sales.csv`    | Stores sales records   |
| `expenses.csv` | Stores expense records |
| `README.md`    | Project documentation  |

## 🚀 Getting Started

### Prerequisites

Make sure **Python 3** is installed on your computer.

Check your Python version:

```bash
python --version
```

### Run the Project

Clone the repository:

```bash
git clone YOUR_REPOSITORY_LINK
```

Move into the project directory:

```bash
cd Sales_Profit_Analyzer
```

Run the program:

```bash
python main.py
```

The program automatically creates `sales.csv` and `expenses.csv` if they don't exist.

## 📋 Main Menu

```text
╔══════════════════════════════════╗
║       SALES & PROFIT ANALYZER    ║
╠══════════════════════════════════╣
║ 1. Add Sale                      ║
║ 2. View Sales                    ║
║ 3. Search Sales                  ║
║ 4. Update Sale                   ║
║ 5. Delete Sale                   ║
║ 6. Add Expense                   ║
║ 7. View Expenses                 ║
║ 8. Sales Analysis                ║
║ 9. Product Analysis              ║
║ 10. Monthly Analysis             ║
║ 11. Exit                         ║
╚══════════════════════════════════╝
```

## 🧮 Calculations

### Revenue

```text
Revenue = Quantity × Selling Price
```

### Cost

```text
Cost = Quantity × Cost Price
```

### Gross Profit

```text
Gross Profit = Revenue − Cost
```

### Net Profit

```text
Net Profit = Gross Profit − Expenses
```

### Gross Profit Margin

```text
Gross Profit Margin = (Gross Profit / Revenue) × 100
```

### Net Profit Margin

```text
Net Profit Margin = (Net Profit / Revenue) × 100
```

## 📊 Analysis

### Sales Analysis

Provides:

- Total units sold
- Total revenue
- Total cost
- Gross profit
- Total expenses
- Net profit
- Gross profit margin
- Net profit margin

### Product Analysis

Analyzes each product based on:

- Units sold
- Revenue
- Cost
- Profit
- Profit margin

### Monthly Analysis

Groups sales by month and calculates:

- Units sold
- Revenue
- Cost
- Profit
- Profit margin

## 🧠 Python Concepts Practiced

This project helped practice:

- Variables and data types
- `if/elif/else`
- Loops
- Functions
- Lists
- Dictionaries
- String manipulation
- File handling
- CSV handling
- Exception handling
- Searching
- Sorting
- Data processing
- Financial calculations

## 🔮 Future Improvements

Planned improvements may include:

- 📈 Matplotlib graphs
- 📊 Visual dashboard
- 🏆 Best-selling product detection
- 💸 Expense-category analysis
- 📄 Automatic report generation
- 📦 Inventory management
- 🔐 Login system
- 📅 Improved date validation

## 🎯 Purpose

The purpose of this project is to practice **Python programming and CSV file handling** by building a practical business-analysis application.

It combines **coding with basic sales and financial analysis** in a simple command-line program.

## 👩‍💻 Author

**Parkhi Verma**

---

⭐ If you find this project useful, consider giving the repository a star!
