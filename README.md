# Habit Tracking Application

## Overview
This is a CLI-based habit tracking application developed in Python.  
It allows users to create, manage, and analyze daily and weekly habits.

## Features
- Create and delete habits
- Track daily/weekly completions
- Calculate streaks
- Analyze habit performance
- Predefined habits for quick start

## Architecture
The application follows a modular design:
- HabitManager → core logic
- StorageStrategy → abstraction layer
- SQLiteStorage / JSONStorage → persistence
- Analytics → data processing

## Design Pattern
Strategy Design Pattern is used to allow flexible storage switching.

## Testing
Unit tests are implemented using `unittest`:
- test_db.py
- test_analytics.py

## How to Run
```bash
python main.py