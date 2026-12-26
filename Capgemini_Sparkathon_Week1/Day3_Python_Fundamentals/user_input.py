"""Day 3: accept a task title and estimated hours from the user."""

task_title = input("Enter a task title: ").strip()
hours_text = input("Enter estimated hours: ").strip()

if not task_title:
    print("Task title cannot be empty.")
else:
    try:
        hours = float(hours_text)
        if hours <= 0:
            print("Hours must be greater than zero.")
        else:
            print(f"Task: {task_title}")
            print(f"Estimated time: {hours:.1f} hour(s)")
    except ValueError:
        print("Please enter a valid number for hours.")
