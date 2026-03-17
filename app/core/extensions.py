from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager

# ประกาศตัวแปร db เปล่าๆ ไว้ก่อน
db = SQLAlchemy()

# ประกาศตัวแปร jwt สำหรับจัดการ JWT Token
jwt = JWTManager()