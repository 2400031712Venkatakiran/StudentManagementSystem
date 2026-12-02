# Student Management System

A command-line Python exercise for managing student records using object-oriented programming.

## Features

- Create student records containing an ID, name, marks, branch, and age.
- Display all students.
- Search for a student by ID.
- Identify the student with the highest marks.
- Calculate pass status and a simple grade from marks.

## Technologies

- Python 3
- Object-oriented programming
- In-memory collections

## Project structure

```text
.
├── student.py
└── README.md
```

## Run

```bash
python student.py
```

Use the numbered terminal menu to add, display, search, and inspect student records.

## Current limitations

- Records exist only for the lifetime of the program.
- Input validation and duplicate-ID handling are limited.
- No database, web API, or automated test suite is included.

## Possible improvements

- Validate user input and enforce unique student IDs.
- Return an explicit result when a search has no match.
- Persist records to a database.
- Add unit tests for grading and topper selection.

## Learning outcomes

Encapsulation, classes, object management, conditional logic, and list processing.