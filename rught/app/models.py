from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Dataset(Base):
    __tablename__ = "datasets"

    id = Column(Integer, primary_key=True)
    fqn = Column(String(255), unique=True, index=True)
    connection = Column(String(100))
    database = Column(String(100))
    schema = Column(String(100))
    table = Column(String(100))
    source_type = Column(String(50))

    columns = relationship("ColumnMetadata", back_populates="dataset")
    upstream = relationship(
        "Lineage",
        foreign_keys="Lineage.downstream_id",
        back_populates="downstream"
    )
    downstream = relationship(
        "Lineage",
        foreign_keys="Lineage.upstream_id",
        back_populates="upstream"
    )

class ColumnMetadata(Base):
    __tablename__ = "columns"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    data_type = Column(String(50))
    dataset_id = Column(Integer, ForeignKey("datasets.id"))

    dataset = relationship("Dataset", back_populates="columns")

class Lineage(Base):
    __tablename__ = "lineage"

    id = Column(Integer, primary_key=True)
    upstream_id = Column(Integer, ForeignKey("datasets.id"))
    downstream_id = Column(Integer, ForeignKey("datasets.id"))

    upstream = relationship("Dataset", foreign_keys=[upstream_id])
    downstream = relationship("Dataset", foreign_keys=[downstream_id])
