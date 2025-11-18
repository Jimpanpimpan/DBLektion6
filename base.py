from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import create_engine

# change 
# database
# driver 
# username
# password
# database_name
# in url below to the correct info
# min url är "mysql+pymysql://kimmo:kimmo123@localhost:3306/delete_me"
your_mysql_url = "database+driver://username:password@localhost:3306/database_name" # Create your local database first in MySQL Workbench! CREATE DATABASE .....

engine = create_engine(your_mysql_url) if your_mysql_url else None
my_session = sessionmaker(bind=engine) if engine else None

class Base(DeclarativeBase):
    pass
