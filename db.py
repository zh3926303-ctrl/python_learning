
import sqlite3

conn = sqlite3.connect ("students.db")
print("Connected")


studentTableschema = """
CREATE TABLE IF NOT EXISTS students(
id INTEGER PRIMARY KEY,
name TEXT NOT NULL,
age INTEGER NOT NULL
)
"""
conn.execute(studentTableschema)

conn.execute(
    "INSERT INTO students(id,name,age) VALUES(?,?,?)",
    (1,"mya mya",16)
)
conn.commit()

studentSchema = """
CREATE TABLES IF NOT EXISTS student(
id INTEGER PRIMARY KEY,
name TEXT NOT NULL,
age INTEGER NOT NULL,
course_id INTEGER,
FOREIGN KEY(course_id) REFERENCES courses(id)
)
"""

coursesSchema = """
CREATE TABLE IF NOT EXISTS courses(
id INTEGER PRIMARY KEY,
title TEXT
)
"""