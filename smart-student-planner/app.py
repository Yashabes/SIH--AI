from flask import Flask, jsonify, request
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, StudentProfile, ClassSchedule, Attendance, Routine, TaskBank
from utils import generate_embedding, generate_random_general_tasks
from plan_generator import generate_daily_plan
import os
from datetime import date

app = Flask(__name__)

# Database setup
DATABASE_URL = "sqlite:///smart_student_planner.db"
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

@app.route('/add-student', methods=['POST'])
def add_student():
    data = request.get_json()
    name = data.get('name')
    career_goal = data.get('career_goal')
    interests = data.get('interests')
    weak_areas = data.get('weak_areas')
    disliked_categories = data.get('disliked_categories')

    if not name:
        return jsonify({"error": "Name is required"}), 400

    student = StudentProfile(
        name=name,
        career_goal=career_goal,
        interests=interests,
        weak_areas=weak_areas,
        disliked_categories=disliked_categories
    )
    session.add(student)
    session.commit()

    return jsonify({"message": "Student added successfully", "student_id": student.id}), 201


@app.route('/generate-plan', methods=['POST'])
def generate_plan():
    data = request.get_json()
    student_id = data.get('student_id')
    if not student_id:
        return jsonify({"error": "student_id is required"}), 400

    student = session.query(StudentProfile).filter_by(id=student_id).first()
    if not student:
        return jsonify({"error": "Student not found"}), 404

    class_schedule = session.query(ClassSchedule).filter_by(student_id=student_id).all()
    task_bank = session.query(TaskBank).all()
    preferences = student.disliked_categories.split(",") if student.disliked_categories else []

    plan = generate_daily_plan(student, class_schedule, task_bank, preferences)

    # Save generated plan to Routine table
    today = date.today()
    for task in plan["tasks"]:
        task_obj = session.query(TaskBank).filter_by(topic=task["topic"]).first()
        if task_obj:
            exists = session.query(Routine).filter_by(student_id=student_id, task_id=task_obj.id, date=today).first()
            if not exists:
                routine = Routine(student_id=student_id, task_id=task_obj.id, completed=False, date=today)
                session.add(routine)
    session.commit()

    return jsonify({
        "message": "Study plan generated successfully.",
        "tasks": plan["tasks"],
        "motivational_message": plan["motivational_message"]
    })


@app.route('/get-today-status', methods=['GET'])
def get_today_status():
    student_id = request.args.get('student_id')
    if not student_id:
        return jsonify({"error": "student_id is required"}), 400

    today = date.today()
    student = session.query(StudentProfile).filter_by(id=student_id).first()
    if not student:
        return jsonify({"error": "Student not found"}), 404

    classes = session.query(ClassSchedule).filter_by(student_id=student_id, class_time=today).all()
    class_schedule = [{"class_name": c.class_name, "class_time": c.class_time} for c in classes]

    attendance = session.query(Attendance).filter_by(student_id=student_id, date=today).first()
    attendance_status = attendance.status if attendance else "Not marked"

    plan = session.query(Routine).filter_by(student_id=student_id,date = today).all()
    plan_summary = []
    for routine in plan:
        task = session.query(TaskBank).filter_by(id=routine.task_id).first()
        if task:
            plan_summary.append({
                "topic": task.topic,
                "description": task.description,
                "category": task.category,
                "link": task.link,
                "completed": routine.completed
            })

    return jsonify({
        "class_schedule": class_schedule,
        "attendance": attendance_status,
        "plan_summary": plan_summary
    })

@app.route('/update-task-status', methods=['POST'])
def update_task_status():
    data = request.get_json()
    student_id = data.get('student_id')
    task_id = data.get('task_id')
    status = data.get('status')

    if not student_id or not task_id or not status:
        return jsonify({"error": "student_id, task_id, and status are required"}), 400

    today = date.today()
    routine = session.query(Routine).filter_by(student_id=student_id, task_id=task_id, date=today).first()
    if not routine:
        return jsonify({"error": "Routine task not found"}), 404

    if status.lower() == "done":
        routine.completed = True
        session.commit()

    # Streak logic
    streak = 1
    for i in range(1, 10):
        prev_day = today.fromordinal(today.toordinal() - i)
        prev_routine = session.query(Routine).filter_by(student_id=student_id, date=prev_day, completed=True).first()
        if prev_routine:
            streak += 1
        else:
            break

    message = "Task marked as done."
    if streak > 1:
        message += f" {streak} days in a row completed! Keep it up!"

    return jsonify({
        "status": "Task status updated successfully.",
        "streak": streak,
        "message": message
    })

@app.route('/feedback-task', methods=['POST'])
def feedback_task():
    data = request.get_json()
    student_id = data.get('student_id')
    task_id = data.get('task_id')
    feedback = data.get('feedback')

    if not student_id or not task_id or not feedback:
        return jsonify({"error": "student_id, task_id, feedback required"}), 400

    student = session.query(StudentProfile).filter_by(id=student_id).first()
    task = session.query(TaskBank).filter_by(id=task_id).first()

    if not student or not task:
        return jsonify({"error": "Student or Task not found"}), 404

    disliked = student.disliked_categories.split(",") if student.disliked_categories else []

    if feedback == "accept":
        message = "Task accepted."
    elif feedback == "change":
        new_task = session.query(TaskBank).filter(~TaskBank.category.in_(disliked)).first()
        if not new_task:
            new_task = generate_random_general_tasks()[0]

        if task.category not in disliked:
            disliked.append(task.category)
            student.disliked_categories = ",".join(disliked)
            session.commit()
        message = f"Task changed to: {new_task['topic'] if isinstance(new_task, dict) else new_task.topic}"
    elif feedback == "skip":
        if task.category not in disliked:
            disliked.append(task.category)
            student.disliked_categories = ",".join(disliked)
            session.commit()
        message = "Task skipped and preference updated."
    else:
        return jsonify({"error": "Invalid feedback type"}), 400

    return jsonify({"status": "Feedback processed successfully", "message": message})

@app.route('/exploration-mode', methods=['GET'])
def exploration_mode():
    tasks = generate_random_general_tasks()[:3]
    return jsonify({
        "tasks": tasks,
        "status": "Exploration mode tasks retrieved successfully."
    })

if __name__ == '__main__':
    Base.metadata.create_all(engine)
    app.run(debug=True)
