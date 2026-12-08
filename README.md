# SQLite ACID Transactions using Python

## 📌 Project Overview

This project demonstrates the implementation of ACID properties in database transactions using Python and SQLite3.

It simulates a simple banking system where users can create accounts, check balances, and transfer money between accounts while maintaining database consistency.

## 🛠️ Technologies Used

- Python
- SQLite3
- Tabulate

## 📚 Concepts Covered

### 1. Atomicity
Atomicity ensures that a transaction is completed entirely or not executed at all.

**Implementation:**
- Transfer money between two accounts.
- Deduct money from the sender.
- Add money to the receiver.
- If any operation fails, rollback the entire transaction.

Methods used:
- `commit()`
- `rollback()`
- `try-except`

### 2. Consistency
Consistency ensures that the database follows predefined rules before and after every transaction.

**Implementation:**
- Account balance cannot be negative.
- Used SQLite CHECK constraints.
- Ensured valid transactions.

Example:

```sql
balance REAL CHECK(balance >= 0)
```

### 3. Isolation
Isolation ensures that concurrent transactions do not interfere with each other.

**Implementation:**
- Created two separate SQLite database connections.
- Performed a DELETE operation using the first connection.
- Retrieved records using the second connection before and after committing the first transaction.
- Observed transaction visibility.

### 4. Durability
Durability ensures that committed changes are permanently stored in the database.

**Implementation:**
- Inserted account records.
- Committed changes using `commit()`.
- Verified that the records remained stored in the database.

## ⚙️ Installation

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the project directory

```bash
cd sqlite-acid-transactions
```

### Step 3: Install dependencies

```bash
pip install tabulate
```

Note: SQLite3 is included in Python's standard library.

### Step 4: Run the application

```bash
python main.py
```

## 💡 Features

- Create bank accounts.
- Store account balances.
- Transfer money between accounts.
- Validate sufficient account balance.
- Handle failed transactions using rollback.
- Demonstrate concurrent database connections.
- Display account records in formatted tables.

## 📂 Database Structure

Table Name: `accounts`

| Column | Data Type | Constraint |
|---|---|---|
| id | INTEGER | PRIMARY KEY AUTOINCREMENT |
| name | TEXT | NOT NULL |
| balance | REAL | CHECK(balance >= 0) |

## 🎯 Learning Outcomes

- Understanding SQLite database connectivity.
- Performing CRUD operations using Python.
- Understanding database transactions.
- Implementing ACID properties.
- Working with multiple database connections.
- Handling transaction failures using exception handling.

## 👨‍💻 Author

**Siddartha SV**

GitHub: https://github.com/svsiddartha
