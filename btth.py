from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get('/courses')
def get_courses():
    return {
    "message": "Lấy danh sách khóa học thành công",
    "data": courses
}
    
@app.get('/courses/search')
def sort_courses(mode: str = None, category: str = None):
    list_course = []
    
    for course in courses: 
        if mode != None and category != None:
            if mode.lower() == course.get('mode').lower() and category.lower() == course.get('category').lower():
                    list_course.append(course)
        elif mode != None or category != None:
            
            if mode != None:
                if mode.lower() == course.get('mode').lower():
                    list_course.append(course)
            
            if category != None:
                if category.lower() == course.get('category').lower():
                    list_course.append(course)
                    
                    
    return list_course

@app.get('/courses/{course_id}')
def find_course(course_id: int):
    for course in courses: 
        if course.get('id') == course_id:
            return course
    return {
        'message': 'Không tồn tại id trên'
    }