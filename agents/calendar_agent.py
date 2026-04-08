from database.db import connect_db

def calendar_agent(input):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO events (event) VALUES (?)", (input,))
    conn.commit()
    conn.close()

    return f"📅 Event stored: {input}"