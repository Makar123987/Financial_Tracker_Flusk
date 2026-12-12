# Financial Tracker

Financial Tracker is a personal finance web application for recording income and expenses, organizing transactions into categories, and keeping an eye on your balance. It brings everyday financial information together in one place, so you can review your transactions and understand how much money you have received and spent.

**Website:** [financial-tracker-flusk.vercel.app](https://financial-tracker-flusk.vercel.app/)

## Features

### Accounts and authentication

- Create an account with your name, surname, email address, and password.
- Log in and log out using a session-based account system.
- Passwords are stored as hashes using Werkzeug's password-hashing utilities.

### Income and expense tracking

- Add income and spending transactions with a description, category, amount, and date.
- View income and spending on separate pages or see all transactions together.
- Open a transaction to review or update its details, including its type and category.
- Delete transactions you no longer need.

### Categories

- Organize transactions with categories.
- Create and rename your own categories.
- View the transactions associated with a category.
- Delete a category. If it contains transactions, the application provides a confirmation flow: transactions are moved to another user category when available, or deleted if no other user category exists.
- Use available system categories alongside your own categories.

### 1. Clone the repository

```bash
git clone https://github.com/Makar123987/Financial_Tracker_Flusk.git
cd Financial_Tracker_Flusk
```

## Project structure

```text
Financial_Tracker_Flusk/
├── app.py                 # Flask routes and application setup
├── database.py            # Database engine and session configuration
├── models.py              # User, category, and transaction models
├── services.py            # Shared category, balance, and access helpers
├── required_modules.py    # Shared imports and application constants
├── templates/             # Server-rendered application pages
├── alembic/               # Alembic configuration and migrations
├── alembic.ini            # Alembic settings
├── Dockerfile             # Application container image
├── docker-compose.yml     # Flask and PostgreSQL services
└── requirements.txt       # Python dependencies
```
