import requests
import os
from utils import generate_embedding, generate_random_general_tasks

CEREBRAS_API_URL = os.getenv('CEREBRAS_API_URL')
CEREBRAS_API_KEY = os.getenv('CEREBRAS_API_KEY')

def generate_daily_plan(student, class_schedule, task_bank, preferences):
    daily_plan = {"tasks": [], "motivational_message": ""}
    from datetime import date
    today = date.today()
    
    # Pinecone-based tasks (stub)
    pinecone_tasks = []  # Implement actual call

    if not pinecone_tasks:
        fallback_tasks = fallback_to_cerebras(student)
        if fallback_tasks:
            daily_plan["tasks"].extend(fallback_tasks)

    if not daily_plan["tasks"]:
        daily_plan["tasks"].extend(generate_random_general_tasks())

    daily_plan["tasks"] = daily_plan["tasks"][:3]
    daily_plan["motivational_message"] = f"You're doing great! {len(daily_plan['tasks'])} tasks to complete today."
    return daily_plan

def fallback_to_cerebras(student):
    prompt = f"Suggest tasks for {student.name} interested in {student.interests}"
    headers = {"Authorization": f"Bearer {CEREBRAS_API_KEY}"}
    data = {"prompt": prompt, "max_tokens": 100}
    try:
        resp = requests.post(CEREBRAS_API_URL, headers=headers, json=data)
        if resp.ok:
            result = resp.json()
            tasks = [{"topic": "Cerebras Task", "description": result.get('choices')[0]['text'], "category": "Fallback", "link": ""}]
            return tasks
    except:
        return []
    return []
