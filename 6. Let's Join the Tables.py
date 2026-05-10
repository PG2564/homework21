import sqlite3

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

# Create tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS classes (
    class_id INTEGER,
    class_name TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS learners (
    learner_id INTEGER,
    learner_name TEXT,
    class_id INTEGER
)
""")

# Insert data
cursor.execute("INSERT INTO classes VALUES (1, 'Grade 10')")
cursor.execute("INSERT INTO learners VALUES (1, 'Angela', 1)")

conn.commit()

# INNER JOIN
cursor.execute("""
SELECT learners.learner_name, classes.class_name
FROM learners
INNER JOIN classes
ON learners.class_id = classes.class_id
""")

print(cursor.fetchall())

conn.close()