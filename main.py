from typing import Optional
from fastapi import FastAPI, Depends
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, Session

app = FastAPI(
    title="EduRisk Analytics API",
    description="FastAPI backend with SQLite & SQLAlchemy database integration (Lab 10)",
    version="1.0.0",
)

# ==========================================
# Lab 10: SQLite & SQLAlchemy Configuration
# ==========================================
DATABASE_URL = "sqlite:///./edurisk.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

Base = declarative_base()


class StudentDB(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(String, unique=True, index=True)
    student_name = Column(String)
    course = Column(String)
    score = Column(Integer)
    attendance = Column(Integer)
    study_hours = Column(Integer)
    risk_level = Column(String)


Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


sample_students_db = [
    StudentDB(
        student_id="S001",
        student_name="Sok Dara",
        course="Web App",
        score=85,
        attendance=90,
        study_hours=12,
        risk_level="Low Risk",
    ),
    StudentDB(
        student_id="S002",
        student_name="Chan Sophea",
        course="Python",
        score=68,
        attendance=75,
        study_hours=8,
        risk_level="Medium Risk",
    ),
    StudentDB(
        student_id="S003",
        student_name="Vuthy",
        course="Statistics",
        score=45,
        attendance=55,
        study_hours=4,
        risk_level="High Risk",
    ),
    StudentDB(
        student_id="S004",
        student_name="Malis",
        course="Python",
        score=92,
        attendance=95,
        study_hours=15,
        risk_level="Low Risk",
    ),
    StudentDB(
        student_id="S005",
        student_name="Rithy",
        course="Web App",
        score=52,
        attendance=58,
        study_hours=5,
        risk_level="High Risk",
    ),
]


def seed_students():
    db = SessionLocal()
    if db.query(StudentDB).count() == 0:
        db.add_all(sample_students_db)
        db.commit()
    db.close()


seed_students()


# ==========================================
# Pydantic Schemas (Lab 09 & Lab 10)
# ==========================================
class RiskCheckRequest(BaseModel):
    student_name: str = Field(min_length=1)
    course: str = Field(min_length=1)
    score: int = Field(ge=0, le=100)
    attendance: int = Field(ge=0, le=100)
    study_hours: int = Field(ge=0)


class StudentCreate(BaseModel):
    student_id: str = Field(min_length=1)
    student_name: str = Field(min_length=1)
    course: str = Field(min_length=1)
    score: int = Field(ge=0, le=100)
    attendance: int = Field(ge=0, le=100)
    study_hours: int = Field(ge=0)
    risk_level: str = Field(min_length=1)


# ==========================================
# In-Memory Sample Data (Lab 08 Endpoints)
# ==========================================
students_data = [
    {
        "student_id": "S001",
        "student_name": "Sok Dara",
        "course": "Web App",
        "score": 85,
        "attendance": 90,
        "study_hours": 12,
        "risk_level": "Low Risk",
    },
    {
        "student_id": "S002",
        "student_name": "Chan Sophea",
        "course": "Python",
        "score": 68,
        "attendance": 75,
        "study_hours": 8,
        "risk_level": "Medium Risk",
    },
    {
        "student_id": "S003",
        "student_name": "Vuthy",
        "course": "Statistics",
        "score": 45,
        "attendance": 55,
        "study_hours": 4,
        "risk_level": "High Risk",
    },
    {
        "student_id": "S004",
        "student_name": "Malis",
        "course": "Python",
        "score": 92,
        "attendance": 95,
        "study_hours": 15,
        "risk_level": "Low Risk",
    },
    {
        "student_id": "S005",
        "student_name": "Rithy",
        "course": "Web App",
        "score": 52,
        "attendance": 58,
        "study_hours": 5,
        "risk_level": "High Risk",
    },
]


# ==========================================
# Home Endpoint (Updated for Lab 10)
# ==========================================
@app.get("/")
def home():
    return {
        "message": "EduRisk Analytics API is running",
        "version": "Lab 10",
        "status": "success",
        "available_endpoints": [
            "/students",
            "/summary",
            "/students/{student_id}",
            "/courses/{course_name}",
            "/filter-students",
            "/risk-check",
            "/db/students",
            "/db/students/{student_id}",
            "/docs",
        ],
    }


# ==========================================
# Lab 08 Endpoints
# ==========================================
@app.get("/students")
def get_students():
    return {
        "status": "success",
        "count": len(students_data),
        "students": students_data,
    }


@app.get("/summary")
def get_summary():
    total_students = len(students_data)
    avg_score = round(sum(s["score"] for s in students_data) / total_students, 2)
    avg_attendance = round(
        sum(s["attendance"] for s in students_data) / total_students, 2
    )
    high_risk_count = sum(1 for s in students_data if s["risk_level"] == "High Risk")

    return {
        "status": "success",
        "total_students": total_students,
        "average_score": avg_score,
        "average_attendance": avg_attendance,
        "high_risk_students": high_risk_count,
    }


@app.get("/students/{student_id}")
def get_student(student_id: str):
    for student in students_data:
        if student["student_id"].lower() == student_id.lower():
            return {"status": "success", "student": student}
    return {"status": "error", "message": "Student not found"}


@app.get("/courses/{course_name}")
def get_students_by_course(course_name: str):
    matched = [
        s for s in students_data if s["course"].lower() == course_name.lower()
    ]
    return {
        "status": "success",
        "course": course_name,
        "count": len(matched),
        "students": matched,
    }


@app.get("/filter-students")
def filter_students(
    course: Optional[str] = None,
    min_score: Optional[int] = None,
    risk_level: Optional[str] = None,
):
    results = students_data
    if course:
        results = [s for s in results if s["course"].lower() == course.lower()]
    if min_score is not None:
        results = [s for s in results if s["score"] >= min_score]
    if risk_level:
        results = [
            s for s in results if s["risk_level"].lower() == risk_level.lower()
        ]

    return {
        "status": "success",
        "count": len(results),
        "students": results,
    }


# ==========================================
# Lab 09 Endpoint
# ==========================================
@app.post("/risk-check")
def risk_check(data: RiskCheckRequest):
    if data.score < 55 or data.attendance < 60:
        risk_level = "High Risk"
        recommendation = "Immediate academic intervention and tutoring required."
    elif data.score < 75 or data.attendance < 80:
        risk_level = "Medium Risk"
        recommendation = "Monitor progress and encourage extra study hours."
    else:
        risk_level = "Low Risk"
        recommendation = "Keep up the strong academic performance."

    return {
        "status": "success",
        "student_name": data.student_name,
        "course": data.course,
        "score": data.score,
        "attendance": data.attendance,
        "study_hours": data.study_hours,
        "risk_level": risk_level,
        "recommendation": recommendation,
    }


# ==========================================
# Lab 10 Database Endpoints
# ==========================================
@app.get("/db/students")
def get_db_students(db: Session = Depends(get_db)):
    students = db.query(StudentDB).all()
    return {
        "status": "success",
        "count": len(students),
        "students": students,
    }


@app.get("/db/students/{student_id}")
def get_db_student(student_id: str, db: Session = Depends(get_db)):
    student = (
        db.query(StudentDB).filter(StudentDB.student_id == student_id).first()
    )

    if student is None:
        return {
            "status": "error",
            "message": "Student not found",
        }

    return {
        "status": "success",
        "student": student,
    }


@app.post("/db/students")
def create_db_student(
    data: StudentCreate,
    db: Session = Depends(get_db),
):
    existing_student = (
        db.query(StudentDB)
        .filter(StudentDB.student_id == data.student_id)
        .first()
    )

    if existing_student:
        return {
            "status": "error",
            "message": "Student ID already exists",
        }

    new_student = StudentDB(**data.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "status": "success",
        "message": "Student created successfully",
        "student": new_student,
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)