from pydantic import BaseModel

class CourseRequest(BaseModel):
    id: int
    course_name: str
    category: str
    instructor_name: str
    tuition_fee: float
    
class CourseAdd(BaseModel):
    course_name: str
    category: str
    instructor_name: str
    tuition_fee: float    