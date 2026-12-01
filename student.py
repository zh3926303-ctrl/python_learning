
import sqlite3
conn = sqlite3.connect("school.db")
print("connected")

studentSchema = """
CREATE TABLE IF NOT EXISTS student(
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
conn.execute(studentSchema)
conn.execute(coursesSchema)

# conn.execute(
#     "INSERT INTO courses(id,title) VALUES(?,?)",
#     (1,"python")
# )

# conn.execute(
#     "INSERT INTO courses(id,title) VALUES(?,?)",
#     (2,"JAVA")
# )


# conn.execute(
#     "INSERT INTO courses(id,title) VALUES(?,?)",
#     (3,"JAVASERIPT")
# )

# conn.commit()


# conn.execute(
#     "INSERT INTO student(id,name,age,course_id) VALUES(?,?,?,?)",
#      (2,"zaw",19,2)
# )
# conn.commit()

conn.execute(
    "DELETE FROM student WHERE id = ?",
    (1,)
)
conn.commit()

conn.execute(
    "UPDATE student SET name = ?, age = ? WHERE id = ?",
    ("Sam",20,2)
)
conn.commit()

conn.execute(
    "UPDATE student SET id = ? WHERE id = ?",
    (1,2)
)
conn.commit()


conn.execute("""
    INSERT INTO student(name,age) VALUES
    ("Aung Aung",16),
    ("Zaw Zaw",17),
    ("Mg Mg",18)
""")
conn.commit()