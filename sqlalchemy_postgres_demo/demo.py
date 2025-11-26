import sqlalchemy
import psycopg2
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker, Mapped, mapped_column

DATABASE_URL="postgresql+psycopg2://todo_user:todo_pass@localhost:5432/todo_db"
engine = create_engine(DATABASE_URL,echo=True)

# class Base(DeclarativeBase):
#     pass

# sessionlocal = sessionmaker(bind=engine)

# class todo(Base):
#     __tablename__ = "todos"

#     id: Mapped[int] = mapped_column(primary_key=True)
#     title: Mapped[str] = mapped_column(String(255))

# Base.metadata.create_all(engine)
sessionlocal = sessionmaker(bind=engine)
session = sessionlocal()

todo = todos