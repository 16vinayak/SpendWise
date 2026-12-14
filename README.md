# SpendWise – Student Expense Tracker

SpendWise is a Python-based, command-line Student Expense Tracker designed to help students manage their daily expenses and monthly budgets.

## Features

- **Add Expense:** Record expenses with title, amount, category, date, payment method and description.
- **View Expenses:** Display all recorded expenses.
- **Delete Expense:** Remove an expense using its ID.
- **Search Expenses:** Search by expense ID, title, category or date.
- **Monthly Summary:** View monthly spending and category-wise expenses.
- **Budget Management:** Set and track monthly budgets.
- **CSV Export:** Export expense records to a CSV file.
- **JSON Persistence:** Save and load expenses and budgets so data remains available after restarting the program.

## Technologies Used

- Python
- JSON – Data storage
- CSV – Expense export
- datetime – Date handling
- math – Numeric validation

## Project Structure

```text
SpendWise/
│
├── main.py
├── README.md
└── .gitignore
```

The application generates its data files locally when needed:

- `spendwise_data.json`
- `spendwise_expenses.csv`

These files are excluded from the public repository to protect personal expense data.

## Getting Started

### Prerequisites

- Python 3 installed
- Git (optional, for cloning the repository)

### Installation

Clone the repository:

```bash
git clone https://github.com/16vinayak/SpendWise.git
```

Move into the project directory:

```bash
cd SpendWise
```

### Run the application

```bash
python main.py
```

On Windows, you can also use:

```bash
py main.py
```

## Screenshots

### Main Menu
![Main Menu](screenshots/main-menu.png)

### View Expenses
![View Expenses](screenshots/view-expenses.png)

### Monthly Summary
![Monthly Summary](screenshots/monthly-summary.png)

## Learning Outcomes

This project helped me practice:

- Python functions
- Lists and dictionaries
- Loops and conditional statements
- Exception handling and input validation
- File handling
- JSON and CSV operations

## Future Improvements

- Better data validation and error handling
- Graphical user interface
- Expense visualization and charts
- More detailed financial reports

## Author

**Vinayak Pandey**

GitHub: [@16vinayak](https://github.com/16vinayak)

---

This project was built as a hands-on Python learning project.
