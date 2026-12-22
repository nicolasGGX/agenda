import sqlite3
from database import load_events

connection = sqlite3.connect("agenda.db")
cursor = connection.execute("SELECT name, start, end FROM events ORDER BY start")
rows = cursor.fetchall()

for row in rows:
    print(row)
    print(row[1])


name = "Révision d'algèbre"
start = "2026-12-19T09:00"
end = "2026-12-19T18:00"
#connection.execute("INSERT INTO events (name, start, end) VALUES (?, ?, ?)", (name, start, end))
#connection.commit()

connection = sqlite3.connect("agenda.db")
for event in load_events(connection):
    print(event)

connection.close()