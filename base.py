from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import create_engine

your_mysql_url = None # Create your local database first in MySQL Workbench! CREATE DATABASE .....

#try:
engine = create_engine(your_mysql_url) if your_mysql_url else None
my_session = sessionmaker(bind=engine) if engine else None
# except Exception as e:
#     print("⚠️⚠️⚠️⚠️⚠️⚠️ Database engine not initialized ⚠️⚠️⚠️⚠️⚠️⚠️")
#     raise


class Base(DeclarativeBase):
    pass