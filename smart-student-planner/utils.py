from sentence_transformers import SentenceTransformer
import random
from datetime import time

model = SentenceTransformer('all-MiniLM-L6-v2')

def generate_embedding(text):
    return model.encode(text).tolist()

def get_free_slots(class_schedule):
    working_start = time(8, 0)
    working_end = time(18, 0)
    sorted_classes = sorted(class_schedule, key=lambda x: x['start_time'])
    free_slots = []
    prev_end = working_start
    for cls in sorted_classes:
        cls_start = cls['start_time']
        if cls_start > prev_end:
            free_slots.append((prev_end, cls_start))
        prev_end = max(prev_end, cls['end_time'])
    if prev_end < working_end:
        free_slots.append((prev_end, working_end))
    return free_slots

def generate_random_general_tasks():
    general_tasks = [
        {"topic": "Intro to Blockchain", "description": "Basics of blockchain tech.", "category": "Technology", "link": "https://coursera.org/learn/blockchain-basics"},
        {"topic": "Swimming Basics", "description": "Learn swimming techniques.", "category": "Health & Fitness", "link": "https://youtube.com/swimming_basics"},
        {"topic": "Learn a New Language", "description": "Duolingo course.", "category": "Personal Development", "link": "https://duolingo.com/"},
    ]
    return random.sample(general_tasks, k=min(3, len(general_tasks)))
