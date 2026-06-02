from datetime import datetime

def validate_task_title(title):
    if not title or len(title.strip()) == 0:
        print("Error : Title cannot be empty.")
        return False
    return True

def validate_task_description(description):
    if not description or len(description.strip()) == 0:
        print("Error : Description cannot be empty.")
        return False
    return True

def validate_task_due_date(due_date):
    try:
        datetime.strptime(due_date, '%Y-%m-%d')
        return True
    except ValueError:
        print("Error : Due date must be in YYYY-MM-DD format.")
        return False