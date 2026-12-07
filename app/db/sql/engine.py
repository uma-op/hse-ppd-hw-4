from sqlalchemy import create_engine

engine = create_engine("postgresql+psycopg://localhost:5432/university")
