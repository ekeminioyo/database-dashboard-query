import sqlite3

def get_records(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM records")
    data = cursor.fetchall()
    conn.close()
    return data

records = get_records("records.db")
for row in records:
    print(row)
