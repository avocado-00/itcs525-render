import os

from fastapi import FastAPI
from sqlmodel import create_engine, text


WELCOME_MESSAGE = "FastAPI + PostgreSQL running!"


def database_url() -> str:
    url = os.getenv("DATABASE_URL")
    if not url:
        raise RuntimeError("DATABASE_URL must be set before starting the application.")
    # Accept Render's legacy postgres:// form with SQLAlchemy 2.
    if url.startswith(("postgres://", "postgresql://")):
        url = "postgresql+psycopg2://" + url.split("://", 1)[1]
    return url


engine = create_engine(database_url(), pool_pre_ping=True)
app = FastAPI(title="ITCS525 Render Lab — Aye Myo Myat (6837919)")


@app.get("/")
def read_root():
    return {"message": WELCOME_MESSAGE}


@app.get("/test-db")
def test_db():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        return {"db_result": result.scalar_one()}
