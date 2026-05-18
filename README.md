# Habit Tracking Application

## Overview
This project is a Command Line Interface (CLI) based habit tracking application developed in Python. The application allows users to create, manage, and analyze daily and weekly habits. The system was designed with a modular architecture to ensure maintainability, scalability, and separation of concerns.

The application helps users monitor their progress by tracking habit completions and calculating streaks over time.

## Features
- Create new habits
- Delete habits
- Mark habits as completed
- Support for daily and weekly habits
- Track completion history
- Calculate habit streaks
- View completion statistics
- Predefined habits for quick setup
- SQLite database persistence
- Optional JSON storage implementation
- Automated unit testing

## Technologies Used
- Python 3
- SQLite3
- Object-Oriented Programming (OOP)
- Strategy Design Pattern
- unittest framework
- GitHub for version control

## Architecture
The application follows a modular architecture with clear separation of responsibilities.

Main Components
HabitManager

Handles the core business logic and user interactions.

Habit

Represents individual habits and manages streak calculations and completion tracking.

StorageStrategy

Defines an abstract interface for data storage implementations.

SQLiteStorage

Stores habits and completions using an SQLite database.

JSONStorage

Alternative storage implementation using JSON files.

## Design Pattern
The project uses the Strategy Design Pattern.

This allows the application to switch between different storage systems (SQLite or JSON) without changing the application logic.

Examples:
manager = HabitManager(SQLiteStorage())
or
manager = HabitManager(JSONStorage())

## Project Structure

habit-tracker/
│
├── main.py
├── manager.py
├── habit.py
├── analytics.py
├── db.py
├── sqlite_storage.py
├── json_storage.py
├── storage_strategy.py
│
├── test_db.py
├── test_analytics.py
│
├── habits.db
├── README.md
└── requirements.txt

## Installation
1.Clone the Repository
    git clone https://github.com/saammoghimi3-maker/habit-tracker-app.git

2.Open the Project Folder
    cd habit-tracker-app

3.Run the Application
    python main.py

## Example Usage
Main Menue:

Habit Tracker
1) Create new habit
2) List habits
3) Mark habit as completed
4) Show streak
5) Delete habit
0) Exit

Creating a Habit:
    Habit name: Exercise
    Description: Run 30 minutes
    Periodicity: daily

Database Structure:

The SQLite database contains two tables:

habits

Stores:

id
name
description
periodicity

completions

Stores:

completion id
habit id
completion date

Foreign key constraints are enabled to maintain relational integrity.

## Testing
Unit tests are implemented using `unittest`:
- test_db.py
- test_analytics.py

Running Test:
    python -m unittest

The tests validate:

habit creation
completion tracking
predefined habit seeding
streak calculations
analytics functions
## How to run
In terminal type Python main.py

## Challenges
Some challenges encountered during development included:

designing a clean modular architecture
implementing flexible storage systems
maintaining separation between logic and persistence
calculating accurate streaks for daily and weekly habits
ensuring test isolation with temporary databases

These challenges helped improve understanding of object-oriented design and software architecture.

## Future Improvements
Possible future extensions include:

graphical user interface (GUI)
web application version
cloud database integration
user authentication
reminders and notifications
advanced analytics and charts
habit categorization

## GitHub Repository
https://github.com/saammoghimi3-maker/habit-tracker-app?utm_source=chatgpt.com

## Author
Saam Moghimi

## License
This project was developed for educational purposes as part of the OOFPP Python course. 





