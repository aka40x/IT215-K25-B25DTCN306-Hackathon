from fastapi import FastAPI, HTTPException
from database import get_db
from models import CourseModels
from sqlalchemy.orm import Session
import response

def get_course_lists(db: Session):
    return db.query(CourseModels).all()

def find_course_by_category(course_category: str,db: Session):
    return db.query(CourseModels).filter(CourseModels.category == course_category).first()
    

def find_course_by_id(course_id: int, db:Session):
    course =  db.query(CourseModels).filter(CourseModels.id == course_id).first()
    
    if not course:
        raise HTTPException(
            status_code=404,
            detail={
                "error": "Not Found",
                "message": "Không tìm thấy khóa học"
            }
        )
    
def add_course(db: Session):
    new_course = CourseModels(
        course_name = new_course.course_name,
        category = new_course.category,
        instructor_name = new_course.instructor_name,
        tuition_fee = new_course.tuition_fee
    )    
    
    db.add(new_course)
    db.commit()
    db.refresh()
    
def delete_course(course_id: int, db: Session):
    found = find_course_by_id(course_id)
    
    if not found:
        raise HTTPException(
            status_code=404,
            detail={
                "error": "Not Found",
                "message": "Không tìm thấy khóa học"
            }
        )
    db.delete(found)
    db.commit()
    db.refresh()

    return found
