import time
import requests
from apscheduler.schedulers.background import BackgroundScheduler
from dotenv import load_dotenv
import os

load_dotenv()

CEREBRAS_API_URL = os.getenv("CEREBRAS_API_URL")
CEREBRAS_API_KEY = os.getenv("CEREBRAS_API_KEY")

def sync_attendance():
    # Logic to sync attendance with the external system
    try:
        response = requests.get(f"{CEREBRAS_API_URL}/attendance", headers={"Authorization": f"Bearer {CEREBRAS_API_KEY}"})
        if response.status_code == 200:
            attendance_data = response.json()
            # Process and update attendance data in the local database
            print("Attendance data synced successfully.")
        else:
            print(f"Failed to sync attendance: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"An error occurred while syncing attendance: {e}")

def start_attendance_sync():
    scheduler = BackgroundScheduler()
    scheduler.add_job(sync_attendance, 'interval', minutes=30)  # Sync every 30 minutes
    scheduler.start()
    print("Attendance sync started.")

if __name__ == "__main__":
    start_attendance_sync()
    while True:
        time.sleep(1)  # Keep the script running to allow the scheduler to work