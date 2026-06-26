# 🗂️ HR Employee Management Database

A Python-MySQL based Human Resource Management System for managing employee records — built to handle the core CRUD operations any HR workflow depends on.

## 📌 Overview

This project implements a relational database schema to store and manage employee data including departments, positions, salaries, and more. All operations are handled through Python-MySQL connectivity, making it easy to interact with the database programmatically.

## ⚙️ Features

| Function | Description |

| `ADDEMPLOYEE()` | Add a new employee record with fields: `EmpID`, `FirstName`, `LastName`, `Email`, `DepartmentName`, `DepartmentID`, `Position` |
| `DISPLAYEMPLOYEE()` | Display all employee records in the database |
| `UPDATEEMPLOYEE()` | Update details of an employee by their `EmpID` |
| `DELETEEMPLOYEE()` | Delete an employee record from the database |
| `displayempid()` | Look up an employee by their `EmpID` |
| `displayfirstname()` | Search and display records by first name |
| `displaydeptname()` | Search and display records by last name |

## 🛠️ Tech Stack

- **Language:** Python
- **Database:** MySQL
- **Connectivity:** Python MySQL Connector (`mysql-connector-python`)

## 🚀 Getting Started

### Prerequisites

```bash
pip install mysql-connector-python
```

### Setup

1. Clone this repository
2. Set up your MySQL database and update the connection credentials in the script
3. Run the main Python file

```bash
python main.py
```

## 📁 Database Schema

Key fields stored per employee:
- `EmpID` — Unique employee identifier
- `FirstName`, `LastName`
- `Email`
- `DepartmentName`, `DepartmentID`
- `Position`


