import streamlit as st
import requests
import pandas as pd

BASE_URL = "https://curd-r665.onrender.com"

st.title("Student CRUD App")

menu = st.sidebar.selectbox(
    "Menu",
    [
        "Create",
        "Read",
        "Update",
        "Delete"
    ]
)

# CREATE
if menu == "Create":

    st.header("Add Student")

    name = st.text_input("Name")
    email = st.text_input("Email")
    age = st.number_input("Age", 1, 100)

    if st.button("Create"):

        payload = {
            "name": name,
            "email": email,
            "age": age
        }

        res = requests.post(
            f"{BASE_URL}/students",
            json=payload
        )

        if res.status_code == 200:
            st.success("Student Added")
        else:
            st.error("Failed")


# READ
elif menu == "Read":

    st.header("Students")

    res = requests.get(f"{BASE_URL}/students")

    if res.status_code == 200:

        df = pd.DataFrame(res.json())

        st.dataframe(df)

    else:
        st.error("Cannot Fetch")


# UPDATE
elif menu == "Update":

    st.header("Update Student")

    student_id = st.number_input("Student ID", 1)

    name = st.text_input("New Name")
    email = st.text_input("New Email")
    age = st.number_input("New Age", 1, 100)

    if st.button("Update"):

        payload = {
            "name": name,
            "email": email,
            "age": age
        }

        res = requests.put(
            f"{BASE_URL}/students/{student_id}",
            json=payload
        )

        if res.status_code == 200:
            st.success("Updated Successfully")
        else:
            st.error("Failed")


# DELETE
elif menu == "Delete":

    st.header("Delete Student")

    student_id = st.number_input("Student ID", 1)

    if st.button("Delete"):

        res = requests.delete(
            f"{BASE_URL}/students/{student_id}"
        )
        if res.status_code == 200:
            st.success("Student Deleted Successfully")
        else:
            st.error(f"Status Code: {res.status_code}")
            st.write(res.text)