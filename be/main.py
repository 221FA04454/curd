from fastapi import FastAPI
from database import supabase
from models import Student

app = FastAPI()


@app.get("/")
def home():
    return {"message": "FastAPI CRUD API"}


# CREATE
@app.post("/students")
def create_student(student: Student):

    response = (
        supabase.table("particpants")
        .insert(student.model_dump())
        .execute()
    )

    return response.data


# READ ALL
@app.get("/students")
def get_students():

    response = (
        supabase.table("particpants")
        .select("*")
        .execute()
    )

    return response.data


# READ ONE
@app.get("/students/{student_id}")
def get_student(student_id: int):

    response = (
        supabase.table("particpants")
        .select("*")
        .eq("id", student_id)
        .execute()
    )

    return response.data


# UPDATE
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    response = (
        supabase.table("particpants")
        .update(student.model_dump())
        .eq("id", student_id)
        .execute()
    )

    return response.data


# DELETE
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    response = (
        supabase.table("particpants")
        .delete()
        .eq("id", student_id)
        .execute()
    )

    return {
        "message": "Deleted Successfully",
        "data": response.data
    }