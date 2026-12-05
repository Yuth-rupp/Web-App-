<<<<<<< HEAD
## Content

# EduRisk Analytics Backend API

This is the Lab 08 FastAPI backend for EduRisk Analytics.

## Description

This backend provides basic API endpoints for student records and dashboard summaries.

## Tools

- Python
- FastAPI
- Uvicorn
- Swagger UI

## How to Run

```bash
uvicorn main:app --reload
```

## Local API URL

```text
http://127.0.0.1:8000
```

## Swagger Documentation

```text
http://127.0.0.1:8000/docs
```

## Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API home information |
| GET | `/students` | Get all students |
| GET | `/summary` | Get dashboard summary |
| GET | `/students/{student_id}` | Get one student by ID |
| GET | `/courses/{course_name}` | Get students by course |
| GET | `/filter-students` | Filter students using query parameters |

## Example Query URLs

```text
/filter-students?course=Python
/filter-students?risk_level=High%20Risk
/filter-students?course=Web%20App&risk_level=High%20Risk
```

## Course Note

This lab focuses on GET endpoints, routing, JSON responses, path parameters, query parameters, and Swagger UI.

Pydantic schemas, POST requests, database integration, authentication, testing, and ML model serving will be covered in later labs.

## Expected Result

Your backend project has clear documentation.
=======
# EduRisk Analytics

A simple Streamlit student data application.

Run it with:

```powershell
streamlit run app.py
```

# EduRisk Analytics

A student performance analysis web application developed using Python and Streamlit.

## Features

- **Home:** Introduction to the application.
- **Dashboard:** Displays student statistics, filters, and interactive charts.
- **Student Data:** Displays student records.
- **Risk Checker:** Identifies students' academic risk levels.
- **About:** Provides project information.

## Risk Classification

| Condition                                       | Risk Level  |
| ----------------------------------------------- | ----------- |
| Score below 60 OR attendance below 60%          | High Risk   |
| Score below 75 OR attendance below 75%          | Medium Risk |
| Score 75 or higher AND attendance 75% or higher | Low Risk    |

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly

## Project Structure

```text
EduRiskAnalysis/
├── app.py
├── students.csv
├── requirements.txt
└── README.md
```

## Installation and Run

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

Open the application at `http://localhost:8501`.

## Dataset

The `students.csv` file contains:

- Student Name
- Course
- Score
- Attendance
- Study Hours

## Conclusion

EduRisk Analytics helps users analyze student performance, visualize data, and identify students who may need additional academic support.

## Student Information

- **Name:** [Your Name]
- **Student ID:** [Your Student ID]
- **Course:** Web App Development for Data Science
- **Lab:** Lab 05 – Visualization and Interactivity
>>>>>>> 7a02f783d3fe0f23cb14845a5809c06075a89712
