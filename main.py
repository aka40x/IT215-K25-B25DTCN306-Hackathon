from fastapi import FastAPI, Depends, status
from database import engine, Base, get_db
from sqlalchemy.orm import Session
from course_service import get_course_lists, find_course_by_category, find_course_by_id, add_course, delete_course
from schemas import CourseAdd

Base.metadata.create_all(bind = engine)

app = FastAPI(title="Hackathon")

@app.get("/")
def check_server():
    return "API đang chạy"

@app.get("/courses")
async def course_lists(db: Session = Depends(get_db)):
    return get_course_lists(db=db)

@app.get("/courses/search?category=...")
async def search_by_category(db: Session = Depends(get_db)):
    return find_course_by_category()

@app.get("/courses/{course_id}")
async def get_courses_by_id(courses: str, db: Session = Depends(get_db)):
    return get_courses_by_id(courses = courses, db = db)

@app.post("/courses", status_code=status.HTTP_201_CREATED, response_model=CourseAdd)
async def add_courses(courses: str, db: Session = Depends(get_db)):
    return add_course(db = db, courses = courses)
    
@app.delete("/course/{course_id}")
async def delete_course(course_id: int, db: Session = Depends(get_db)):
    return delete_course(course_id = course_id, db = db)



