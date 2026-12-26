"""Day 3: examples of common Python data types."""

project_name = "Task Tracker"  # str
tasks_completed = 3             # int
completion_rate = 60.0          # float
is_submitted = False            # bool

values = {
    "Project name": project_name,
    "Tasks completed": tasks_completed,
    "Completion rate": completion_rate,
    "Submitted": is_submitted
}

for label, value in values.items():
    print(f"{label}: {value} ({type(value).__name__})")
