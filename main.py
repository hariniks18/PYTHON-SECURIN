
from fastapi import FastAPI
import mysql.connector

app = FastAPI()
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="harini",
        database="recipes_db"
    )
@app.get("/recipes")
def get_recipes(page: int = 1, limit: int = 10, sort_by: str = "rating"):
    offset = (page - 1) * limit
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    sql = "SELECT * FROM recipes ORDER BY " + sort_by + " LIMIT %s OFFSET %s"
    cursor.execute(sql, (limit, offset))
    data = cursor.fetchall()
    cursor.close()
    conn.close()

    return data
@app.get("/search")
def search_recipes(title: str = "", cuisine: str = ""):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    sql = "SELECT * FROM recipes WHERE title LIKE %s AND cuisine LIKE %s"
    cursor.execute(sql, (f"%{title}%", f"%{cuisine}%"))
    data = cursor.fetchall()
    cursor.close()
    conn.close()

    return data

