import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Vishnu@sql1",
        database="sentiment_db"
    )

def save_result(tweet, sentiment, positive, neutral, negative):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO tweet_result
        (tweet, sentiment, positive, neutral, negative)
        VALUES (%s, %s, %s, %s, %s)
        """,
        (tweet, sentiment, positive, neutral, negative)
    )

    conn.commit()
    cursor.close()
    conn.close()

def get_last_predictions():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True, buffered=True)

    cursor.execute(
        """
        SELECT tweet, sentiment, positive, neutral, negative, created_at
        FROM tweet_result
        ORDER BY created_at DESC
        LIMIT 5
        """
    )

    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return results