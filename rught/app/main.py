
# from fastapi import FastAPI, Depends, HTTPException
# from sqlalchemy.orm import Session

# from app.database import engine, SessionLocal
# from app.models import Base, Dataset, ColumnMetadata, Lineage
# from app.schemas import DatasetCreate, LineageCreate
# from sqlalchemy import func

# app = FastAPI(
#     title="Metadata Service",
#     version="1.0.0",
#     docs_url="/docs",
#     redoc_url="/redoc",
#     openapi_url="/openapi.json"
# )

# # Create database tables
# Base.metadata.create_all(bind=engine)

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# @app.get("/")
# def home():
#     return {"message": "Metadata Service is running"}

# @app.post("/datasets")
# def add_dataset(dataset: DatasetCreate, db: Session = Depends(get_db)):
#     existing = db.query(Dataset).filter(Dataset.fqn == dataset.fqn).first()
#     if existing:
#         raise HTTPException(status_code=400, detail="Dataset already exists")

#     parts = dataset.fqn.split(".")
#     if len(parts) != 4:
#         raise HTTPException(
#             status_code=400,
#             detail="Invalid FQN format. Use connection.database.schema.table"
#         )

#     new_dataset = Dataset(
#         fqn=dataset.fqn,
#         connection=parts[0],
#         database=parts[1],
#         schema=parts[2],
#         table=parts[3],
#         source_type=dataset.source_type
#     )

#     db.add(new_dataset)
#     db.commit()
#     db.refresh(new_dataset)

#     for col in dataset.columns:
#         column = ColumnMetadata(
#             name=col.name,
#             data_type=col.data_type,
#             dataset_id=new_dataset.id
#         )
#         db.add(column)

#     db.commit()
#     return {"message": "Dataset added successfully", "fqn": dataset.fqn}


# from sqlalchemy import func

# @app.get("/datasets/search")
# def search_datasets(q: str, db: Session = Depends(get_db)):
#     results = []
#     seen = set()
#     q = q.lower()

#     # 1️⃣ Table name (Priority 1)
#     datasets = db.query(Dataset).filter(
#         func.lower(Dataset.table).like(f"%{q}%")
#     ).all()
#     for d in datasets:
#         if d.fqn not in seen:
#             results.append({"priority": 1, "fqn": d.fqn})
#             seen.add(d.fqn)

#     # 2️⃣ Column name (Priority 2)
#     columns = db.query(ColumnMetadata).filter(
#         func.lower(ColumnMetadata.name).like(f"%{q}%")
#     ).all()
#     for c in columns:
#         if c.dataset.fqn not in seen:
#             results.append({"priority": 2, "fqn": c.dataset.fqn})
#             seen.add(c.dataset.fqn)

#     # 3️⃣ Schema name (Priority 3)
#     datasets = db.query(Dataset).filter(
#         func.lower(Dataset.schema).like(f"%{q}%")
#     ).all()
#     for d in datasets:
#         if d.fqn not in seen:
#             results.append({"priority": 3, "fqn": d.fqn})
#             seen.add(d.fqn)

#     # 4️⃣ Database name (Priority 4)
#     datasets = db.query(Dataset).filter(
#         func.lower(Dataset.database).like(f"%{q}%")
#     ).all()
#     for d in datasets:
#         if d.fqn not in seen:
#             results.append({"priority": 4, "fqn": d.fqn})
#             seen.add(d.fqn)

#     # Sort by priority
#     results.sort(key=lambda x: x["priority"])
#     return results




# @app.post("/lineage")
# def add_lineage(data: LineageCreate, db: Session = Depends(get_db)):
#     upstream = db.query(Dataset).filter(Dataset.fqn == data.upstream_fqn).first()
#     downstream = db.query(Dataset).filter(Dataset.fqn == data.downstream_fqn).first()

#     if not upstream or not downstream:
#         raise HTTPException(status_code=404, detail="Dataset not found")

#     if has_cycle(db, downstream.id, upstream.id):
#         raise HTTPException(status_code=400, detail="Invalid lineage: cycle detected")

#     lineage = Lineage(
#         upstream_id=upstream.id,
#         downstream_id=downstream.id
#     )

#     db.add(lineage)
#     db.commit()

#     return {
#         "message": "Lineage added successfully",
#         "upstream": data.upstream_fqn,
#         "downstream": data.downstream_fqn
#     }




from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import engine, SessionLocal
from app.models import Base, Dataset, ColumnMetadata, Lineage
from app.schemas import DatasetCreate, LineageCreate

# ------------------------------------
# Create FastAPI App
# ------------------------------------
app = FastAPI(
    title="Metadata Service",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

# ------------------------------------
# Create tables
# ------------------------------------
Base.metadata.create_all(bind=engine)

# ------------------------------------
# Database Dependency
# ------------------------------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ------------------------------------
# Root API
# ------------------------------------
@app.get("/")
def home():
    return {"message": "Metadata Service is running"}

# ------------------------------------
# 1️⃣ ADD DATASET API
# ------------------------------------
@app.post("/datasets")
def add_dataset(dataset: DatasetCreate, db: Session = Depends(get_db)):

    existing = db.query(Dataset).filter(Dataset.fqn == dataset.fqn).first()
    if existing:
        raise HTTPException(status_code=400, detail="Dataset already exists")

    parts = dataset.fqn.split(".")
    if len(parts) != 4:
        raise HTTPException(
            status_code=400,
            detail="Invalid FQN format. Use connection.database.schema.table"
        )

    new_dataset = Dataset(
        fqn=dataset.fqn,
        connection=parts[0],
        database=parts[1],
        schema=parts[2],
        table=parts[3],
        source_type=dataset.source_type
    )

    db.add(new_dataset)
    db.commit()
    db.refresh(new_dataset)

    for col in dataset.columns:
        column = ColumnMetadata(
            name=col.name,
            data_type=col.data_type,
            dataset_id=new_dataset.id
        )
        db.add(column)

    db.commit()

    return {
        "message": "Dataset added successfully",
        "fqn": dataset.fqn
    }

# ------------------------------------
# 2️⃣ SEARCH API (PRIORITY BASED)
# ------------------------------------
@app.get("/datasets/search")
def search_datasets(q: str, db: Session = Depends(get_db)):
    results = []
    seen = set()
    q = q.lower()

    # Priority 1 → Table name
    datasets = db.query(Dataset).filter(
        func.lower(Dataset.table).like(f"%{q}%")
    ).all()
    for d in datasets:
        if d.fqn not in seen:
            results.append({"priority": 1, "fqn": d.fqn})
            seen.add(d.fqn)

    # Priority 2 → Column name
    columns = db.query(ColumnMetadata).filter(
        func.lower(ColumnMetadata.name).like(f"%{q}%")
    ).all()
    for c in columns:
        if c.dataset.fqn not in seen:
            results.append({"priority": 2, "fqn": c.dataset.fqn})
            seen.add(c.dataset.fqn)

    # Priority 3 → Schema
    datasets = db.query(Dataset).filter(
        func.lower(Dataset.schema).like(f"%{q}%")
    ).all()
    for d in datasets:
        if d.fqn not in seen:
            results.append({"priority": 3, "fqn": d.fqn})
            seen.add(d.fqn)

    # Priority 4 → Database
    datasets = db.query(Dataset).filter(
        func.lower(Dataset.database).like(f"%{q}%")
    ).all()
    for d in datasets:
        if d.fqn not in seen:
            results.append({"priority": 4, "fqn": d.fqn})
            seen.add(d.fqn)

    results.sort(key=lambda x: x["priority"])
    return results

# ------------------------------------
# 3️⃣ CYCLE DETECTION (DFS)
# ------------------------------------
def has_cycle(db: Session, start_id: int, target_id: int) -> bool:
    stack = [start_id]
    visited = set()

    while stack:
        current = stack.pop()
        if current == target_id:
            return True

        visited.add(current)

        edges = db.query(Lineage).filter(Lineage.upstream_id == current).all()
        for edge in edges:
            if edge.downstream_id not in visited:
                stack.append(edge.downstream_id)

    return False

# ------------------------------------
# 4️⃣ LINEAGE API
# ------------------------------------
@app.post("/lineage")
def add_lineage(data: LineageCreate, db: Session = Depends(get_db)):

    upstream = db.query(Dataset).filter(Dataset.fqn == data.upstream_fqn).first()
    downstream = db.query(Dataset).filter(Dataset.fqn == data.downstream_fqn).first()

    if not upstream or not downstream:
        raise HTTPException(status_code=404, detail="Dataset not found")

    if has_cycle(db, downstream.id, upstream.id):
        raise HTTPException(
            status_code=400,
            detail="Invalid lineage: cycle detected"
        )

    lineage = Lineage(
        upstream_id=upstream.id,
        downstream_id=downstream.id
    )

    db.add(lineage)
    db.commit()

    return {
        "message": "Lineage added successfully",
        "upstream": data.upstream_fqn,
        "downstream": data.downstream_fqn
    }
