import json
import os
from datetime import datetime
from tkinter import messagebox

DATA_FILE = "data.json"

def load_students():
    """Load student data from JSON file"""
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r') as file:
                data = json.load(file)
                return data.get('students', [])
        else:
            return []
    except Exception as e:
        print(f"Error loading data: {e}")
        return []

def save_students(students):
    """Save student data to JSON file"""
    try:
        data = {
            'students': students,
            'last_updated': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        with open(DATA_FILE, 'w') as file:
            json.dump(data, file, indent=4)
    except Exception as e:
        print(f"Error saving data: {e}")
        messagebox.showerror("Save Error", "Failed to save data to file")
