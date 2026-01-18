# Metadata Service

## Overview
This project is a Metadata Service built using *FastAPI* and *MySQL*.
It allows registering datasets, searching metadata, and managing dataset lineage
with cycle detection.

---

## Tech Stack
- Python
- FastAPI
- MySQL
- SQLAlchemy
- Uvicorn

## Project Structure
```
metadata_service/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   
│
├── README.md



## Setup Instructions

#1 Create Virtual Environment

python venv rught


Activate:

rught\Scripts\activate



#3 Configure Database

DATABASE_URL=mysql+pymysql://root:root@localhost/metadata_db


Create database in MySQL:
```sql
CREATE DATABASE metadata_db;


#4️ Run Application

uvicorn app.main:app --reload


Open Swagger UI:

http://127.0.0.1:8000/
http://127.0.0.1:8000/docs




# Add Dataset

POST /datasets

# Search Dataset

GET /datasets/search?q=orders


# Add Lineage

POST /lineage


## Key Features
- Dataset metadata management
- Column metadata storage
- Priority-based search
- Lineage tracking
- Cycle detection using DFS



###This project is a Metadata Service built using FastAPI and MySQL. It is used to store and manage information about datasets, such as their table name, schema, database, and columns. Each dataset is added using a Fully Qualified Name (FQN) in the format connection.database.schema.table.
The application provides a search feature that allows users to find datasets by table name, column name, schema, or database, and the results are returned based on priority. It also supports dataset lineage, which shows how one dataset depends on another###

###This follows a layered architecture.
FastAPI is used as the API layer to handle client requests and responses.
Pydantic schemas are used for request validation and data consistency.
MySQL is used as the persistence layer to store datasets, columns, and lineage information.###


