# Personal Expense Tracker

## Project Overview

Personal Expense Tracker is a simple Python-based
application that helps users manage and analyze their
daily expenses.

Users can add expenses, view expense records,
calculate total spending, and generate category-wise
expense summaries.

## Features

- Add new expenses
- View all expense records
- Calculate total expenses
- Category-wise expense summary
- Input validation
- Error handling
- CSV-based data storage
- Application logging
- Automated unit testing

## Technologies Used

- Python 3
- CSV
- Datetime
- Logging
- Pytest

## Project Structure

```text
Personal-Expense-Tracker/
├── main.py
├── expense.py
├── validator.py
├── storage.py
├── data/
│   └── expenses.csv
├── logs/
├── tests/
│   └── test_expense.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Requirements

- Python 3.9 or above
- pip
- Pytest

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd Personal-Expense-Tracker
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the Application

```bash
python main.py
```

## Run Tests

```bash
python -m pytest -v
```

## Data Storage

Expense records are stored in a CSV file
inside the data directory.

The application automatically creates the file
when it is first executed.

## Error Handling

The application handles:

- Invalid amount entries
- Invalid date formats
- Empty category values
- File access errors
- Unexpected application errors

## Logging

Application activities and errors are recorded
in logs/app.log.

## Future Improvements

- Monthly expense reports
- Graphical user interface
- Expense export options

## Author

Ganesh Pudi

## License

This project is developed for educational
and internship purposes.