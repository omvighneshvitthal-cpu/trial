# Smart-Task Academic Project Manager

## Overview
Smart-Task is a desktop application designed for university students to manage their academic workload. It's built with Python using the Tkinter GUI framework and an SQLite backend. The application strictly follows the Model-View-Controller (MVC) and Object-Oriented Programming (OOP) paradigms as per the coursework requirements.

## Features
- **Task Management**: Full CRUD capability with a priority ranking and status tracking.
- **Deadline Tracker & Calendar**: Integrated calendar view showing upcoming deadlines color-coded based on urgency.
- **Dashboard**: High-level statistical summary showing total tasks, pending tasks, completed tasks, and upcoming deadlines.
- **Settings**: Adjust application preferences, including toggling between Light and Dark themes.
- **Robust UI**: Input validation and alert dialogues utilizing Tkinter messageboxes.

## Installation
Dependencies:
- Python 3+
- `tkcalendar`

To install requirements:
```bash
pip install -r requirements.txt
```

## Running the Application
To start the program, run:
```bash
python main.py
```

## Testing
Run unit tests for the MVC components via:
```bash
python -m unittest test_app.py
```

## Code Structure (MVC)
- `database.py`: Handles SQLite configurations and tables.
- `model.py`: Database operations, `TaskManager` logic, and `Task` definition.
- `view.py`: `MainView` mapping to the Tkinter UI and elements.
- `controller.py`: Interacts between the views and models.
- `main.py`: Entrypoint for initialising all components.
