# This file will contain our SQLAlchemy declarative base.

# Why do we need it?
# When we define our URL database model later, SQLAlchemy needs a common base from which our ORM models inherit.
# This allows SQLAlchemy to identify and manage our database tables.


from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass
