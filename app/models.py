from .database import get_connection

def save_log(prompt, difficulty, model_used, cost):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
        INSERT INTO logs (prompt, difficulty, model_used, cost)
        VALUES (%s, %s, %s, %s)
    """

    cursor.execute(query, (prompt, difficulty, model_used, cost))
    conn.commit()
    cursor.close()
    conn.close()
