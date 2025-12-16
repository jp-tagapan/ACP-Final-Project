# TrackEd: Educational Assistance Grantee Tracker

## Overview
A barangay-level desktop application designed to systematically identify and monitor students receiving educational assistance and scholarships. Ensures fair distribution of government support and helps bridge the gap for individuals unable to access educational aid.

**SDG 1: No Poverty** – Promotes fairness and equal access to government educational assistance.

## Features
- Register students with complete information (Add)
- Track scholarship requirements (Birth Certificate, Enrollment Form, School ID, Valid ID)
- View, update, and delete student records
- Save and export data to JSON format
- User-friendly GUI with easy navigation

## System Requirements
- **Python 3.7 or higher** (Python 3.8+ recommended)
- **Required Libraries**: tkinter, tkinter.ttk, json, datetime, os

## How to Run
1. Download the TrackEd zip file
2. Run `python main.py` using Visual Studio Code
3. Enter your barangay name
4. Navigate between Student Registration and Scholars Record pages

## Python Concepts Used
- **OOP**: `TrackEdApp` class
- **File I/O**: JSON read/write
- **GUI**: Tkinter and tkinter.ttk (`Treeview`, frames, buttons, entries)
- **Date/Time Operations**: `datetime` module for timestamps
- **Error Handling**: Try-except
- **Modular Design**: Separate modules

## Sample Data
- {1, "Juan A. Dela Cruz", 20, "Batangas State University", "1st Year", "Jose B. Dela Cruz", "Jane A. Dela Cruz", "Complete", "2025-12-13 18:36:12"}
- {2, "Susan O. Perez", 22, "Batangas State University", "3rd Year", "Boyet L. Perez", "Myrna O. Perez", "Inomplete", "2025-12-29 08:48:32"}