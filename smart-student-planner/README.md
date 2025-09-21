# Smart Student Planner System

## Overview
The Smart Student Planner System is a web application built using Flask, SQLite, and external APIs (Cerebras + Pinecone). It aims to assist students in organizing their daily tasks, tracking their progress, and providing personalized study plans based on their profiles and preferences.

## Features
- Displays today's class schedule and attendance.
- Generates a personalized study plan with a maximum of 2-3 tasks.
- Provides motivational messages for task completion streaks.
- Allows interactive feedback on tasks with options to accept, change, or skip.
- Tracks student habits and preferences to improve task recommendations over time.
- Fallback mechanism using Cerebras when no tasks are available from the primary sources.

## Project Structure
```
smart-student-planner
├── app.py                # Main entry point for the application with REST APIs
├── models.py             # Data models for the application
├── utils.py              # Utility functions for various tasks
├── plan_generator.py      # Generates structured daily study plans
├── recommender.py        # Queries Pinecone for task recommendations
├── attendance_sync.py    # Synchronizes attendance data with external systems
├── seed_tasks.py         # Seeds initial tasks into the database and Pinecone
├── requirements.txt      # Lists project dependencies
├── .env                  # Environment variables for API keys and configurations
└── README.md             # Documentation for the project
```

## Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   cd smart-student-planner
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

5. Create a `.env` file in the root directory and add your API keys:
   ```
   CEREBRAS_API_KEY=<your_cerebras_api_key>
   CEREBRAS_API_URL=<your_cerebras_api_url>
   PINECONE_API_KEY=<your_pinecone_api_key>
   PINECONE_ENV=<your_pinecone_environment>
   ```

6. Run the application:
   ```
   python app.py
   ```

## Usage
- Access the application through your web browser at `http://localhost:5000`.
- Use the provided REST APIs to interact with the system.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.