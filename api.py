from fastapi import FastAPI
import sqlite3

app = FastAPI()

def get_db():
    conn = sqlite3.connect("prices.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.get("/")
def home():
    return {"status": "running"}

@app.get("/products")
def products():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT name, price, link FROM products LIMIT 50")
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]
