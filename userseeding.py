from typing import List
from faker import Faker
from sqlalchemy import func, select
from sqlalchemy.orm import Session
from user import User
from base import engine

NUMBER_OF_USERS_TO_SEED = 500

class UserSeedingService():


    @staticmethod
    def seed_users() -> None:
        fake: Faker = Faker()
        Faker.seed(1234)  # Set specific seed = Same result every time

        users: List[User] = []

        for _ in range(NUMBER_OF_USERS_TO_SEED):
            first: str = fake.first_name()
            last: str = fake.last_name()

            user: User = User(
                first_name=first,
                last_name=last,
                email=fake.unique.email(),
                username=fake.unique.user_name(),
                phone=fake.phone_number(),
                city=fake.city(),
                country=fake.country()
            )
            users.append(user)

        with Session(engine) as session:
            """
            There is an error with the seeding logic. 
            It should only seed users if the table is empty

            Hint: use the debugger on row 43
            """
            x = session.scalar(select(func.count(User.id)))
            if session.scalar(select(func.count(User.id))) == 0:
                return
            session.add_all(users)
            session.commit()
