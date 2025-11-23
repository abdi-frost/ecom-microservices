# test_db.py
from app.db.session import engine

try:
    conn = engine.connect()
    print("DB connection OK!")
    conn.close()
except Exception as e:
    print("DB connection failed:", e)
