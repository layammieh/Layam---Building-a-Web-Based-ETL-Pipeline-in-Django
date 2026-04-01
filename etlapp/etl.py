import pandas as pd
from .models import StudentRaw, StudentClean

def run_etl(file_path="students.csv"):
    # 1. EXTRACT: Read CSV and save to StudentRaw table
    data = pd.read_csv(file_path)
    StudentRaw.objects.all().delete() # Clear old raw data
    
    for _, row in data.iterrows():
        StudentRaw.objects.create(
            student_id=row['id'],
            name=row.get('name'), # Handles missing names
            course=row.get('course')
        )

    # 2. TRANSFORM: Clean the data in memory
    raw_records = StudentRaw.objects.all()
    cleaned_list = []

    for student in raw_records:
        # Standardizing: Fix missing values and Title Case names
        clean_name = student.name.title() if student.name else "Unknown"
        clean_course = student.course.upper() if student.course else "NOT ASSIGNED"
        
        cleaned_list.append({
            "student_id": student.student_id,
            "full_name": clean_name,
            "course": clean_course
        })

    # 3. LOAD: Save to the final StudentClean table
    StudentClean.objects.all().delete() # Clear old clean data
    for item in cleaned_list:
        StudentClean.objects.create(**item)
    
    print("ETL Pipeline executed successfully!")