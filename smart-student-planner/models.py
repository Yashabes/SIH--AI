from sqlalchemy import Column, Integer, String, ForeignKey, Text, Boolean, Date
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class StudentProfile(Base):
    __tablename__ = 'student_profiles'
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    career_goal = Column(String)
    interests = Column(Text)
    weak_areas = Column(Text)
    disliked_categories = Column(Text)

class ClassSchedule(Base):
    __tablename__ = 'class_schedules'
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('student_profiles.id'), nullable=False)
    class_name = Column(String, nullable=False)
    class_time = Column(String, nullable=False)
    
    student = relationship("StudentProfile", back_populates="class_schedules")

class Attendance(Base):
    __tablename__ = 'attendance'
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('student_profiles.id'), nullable=False)
    date = Column(String, nullable=False)
    status = Column(String, nullable=False)
    
    student = relationship("StudentProfile", back_populates="attendance_records")

class Routine(Base):
    __tablename__ = 'routines'
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('student_profiles.id'), nullable=False)
    task_id = Column(Integer, ForeignKey('task_bank.id'), nullable=False)
    completed = Column(Boolean, default=False)
    date = Column(Date)

    student = relationship("StudentProfile", back_populates="routines")
    task = relationship("TaskBank", back_populates="routines")

class TaskBank(Base):
    __tablename__ = 'task_bank'
    
    id = Column(Integer, primary_key=True)
    source = Column(String, nullable=False)
    category = Column(String, nullable=False)
    topic = Column(String, nullable=False)
    description = Column(String, nullable=False)
    link = Column(String, nullable=False)

StudentProfile.class_schedules = relationship("ClassSchedule", order_by=ClassSchedule.id, back_populates="student")
StudentProfile.attendance_records = relationship("Attendance", order_by=Attendance.id, back_populates="student")
StudentProfile.routines = relationship("Routine", order_by=Routine.id, back_populates="student")
TaskBank.routines = relationship("Routine", back_populates="task")
