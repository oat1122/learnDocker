import os
import psycopg2
from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    try:
        # ลองเชื่อมต่อ Database โดยใช้ตัวแปร DATABASE_URL จาก docker-compose.yml
        conn = psycopg2.connect(os.environ['DATABASE_URL'])
        conn.close()
        return "Hello from Docker! 🐳 My Flask app is running AND successfully connected to PostgreSQL! 🐘🎉"
    except Exception as e:
        return f"Flask is running, but database connection failed 😢. Error: {e}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)