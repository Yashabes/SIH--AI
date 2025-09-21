from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import TaskBank, Base

DATABASE_URL = "sqlite:///smart_student_planner.db"
engine = create_engine(DATABASE_URL, echo=True)
Session = sessionmaker(bind=engine)
session = Session()

# Create tables if they don't exist
Base.metadata.create_all(engine)

def seed_initial_tasks():
    tasks = [
        TaskBank(
            source="LeetCode",
            category="DSA",
            topic="Arrays",
            description="Two Sum Problem",
            link="https://leetcode.com/problems/two-sum/"
        ),
        TaskBank(
            source="Coursera",
            category="Technology",
            topic="Blockchain",
            description="Introduction to Blockchain Technology",
            link="https://www.coursera.org/learn/blockchain-basics"
        ),
        TaskBank(
            source="YouTube",
            category="Health & Fitness",
            topic="Swimming",
            description="Swimming Basics Tutorial",
            link="https://www.youtube.com/watch?v=swimming_basics"
        ),
        TaskBank(
            source="Udemy",
            category="Personal Development",
            topic="Time Management",
            description="Time Management Strategies Course",
            link="https://www.udemy.com/course/time-management/"
        ),
        TaskBank(
            source="Khan Academy",
            category="Technology",
            topic="Python",
            description="Introduction to Python Programming",
            link="https://www.khanacademy.org/computing/computer-programming/python"
        ),
    ]

    session.add_all(tasks)
    session.commit()
    print("Initial tasks seeded successfully.")

if __name__ == "__main__":
    seed_initial_tasks()