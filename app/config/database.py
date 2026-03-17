from sqlmodel import create_engine, Session ,text
import os
from dotenv import load_dotenv
from typing import Annotated
from fastapi import Depends

load_dotenv()

engine = create_engine(os.getenv("DATABASE_URL") , echo = os.getenv("DEBUG" , "False" ) == "True")


def check_db_connection():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        print("Database connected!")
    except Exception as e:
        print(f"Database connection failed: {e}")
        raise


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]
