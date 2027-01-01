import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
# - Reading the DATABASE_URL from our environment configuration.
# - Creating the SQLAlchemy Engine.
# - Configuring the database connection pool.
# - Creating a session factory.
# - Providing a database session to FastAPI endpoints.
# - Closing sessions properly after requests.


# 1. Load the database URL – Read the PostgreSQL connection string from .env.
# 2. Create the Engine – Establish SQLAlchemy's database connection infrastructure.
# 3. Create the SessionLocal – A session factory that creates individual database sessions.
# 4. Create the get_db dependency – Provide a session to FastAPI endpoints and ensure it closes after use.


load_dotenv()  # Load environment variables from .env file
DATABASE_URL=os.getenv("DATABASE_URL")  # Read the DATABASE_URL from environment variables
engine=create_engine(DATABASE_URL,pool_pre_ping=True)
Sessionlocal=sessionmaker(bind=engine,autocommit=False,autoflush=False)

def get_db():
    db=Sessionlocal()
    try:
        yield db
    finally:
        db.close()
        
