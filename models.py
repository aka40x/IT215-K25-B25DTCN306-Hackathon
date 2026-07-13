from sqlalchemy import Column, String, Integer, Float
from database import Base, engine

class CourseModels(Base):
    __tablename__= "courses"
    
    id= Column(Integer, primary_key = True, index = True, autoincrement = True)
    course_name = Column(String(50), nullable= False)
    category = Column(String(100), nullable=False)
    instructor_name = Column(String(100), nullable= False)
    tuition_fee = Column(Float, nullable= False)
    
    