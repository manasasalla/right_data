# Metadata Service

## Overview
This project is a Metadata Service built using **FastAPI** and **MySQL**.
It allows registering datasets, searching metadata, and managing dataset lineage
with cycle detection.

---

## Tech Stack
- Python 3.8+
- FastAPI
- MySQL
- SQLAlchemy
- Uvicorn

---

## Project Structure
```
metadata_service/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── __init__.py
│
├── README.md
└── requirements.txt
```

---

## Setup Instructions

### 1️⃣ Create Virtual Environment
```bash
python -m venv venv
```

Activate:
- Windows:
```bash
venv\Scripts\activate
```

---

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

---

### 3️⃣ Configure Database
Create a `.env` file:
```
DATABASE_URL=mysql+pymysql://root:root@localhost/metadata_db
```

Create database in MySQL:
```sql
CREATE DATABASE metadata_db;
```

---

### 4️⃣ Run Application
```bash
uvicorn app.main:app --reload
```

Open Swagger UI:
```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Add Dataset
```
POST /datasets
```

### Search Dataset
```
GET /datasets/search?q=orders
```

### Add Lineage
```
POST /lineage
```

---

## Key Features
- Dataset metadata management
- Column metadata storage
- Priority-based search
- Lineage tracking
- Cycle detection using DFS
- Swagger API documentation

---

## Interview Explanation
"I built a Metadata Service using FastAPI and MySQL.  
It supports dataset registration using FQN, priority-based search, and lineage
tracking with cycle detection using graph traversal."



