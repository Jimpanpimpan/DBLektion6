from typing import Annotated
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String, DateTime
from base import Base
from datetime import datetime, timezone


int_pk = Annotated[int, mapped_column(Integer, primary_key=True, autoincrement=True)]
str_255 = Annotated[str, mapped_column(String(255))]

class User(Base):
    __tablename__ = "my_users"

    id: Mapped[int_pk]
    first_name: Mapped[str_255]
    last_name: Mapped[str_255]
    email: Mapped[str_255] = mapped_column(unique=True)

    """
    Please add your missing columns here.
    Read userseeding.py to find out the missing columns
    """

    def __repr__(self) -> str:
        return f"{self.id} {self.first_name}"