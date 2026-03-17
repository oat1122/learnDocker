import os
from flask import Flask, jsonify
from app.core.extensions import db, jwt

def create_app():
    # 1. สร้างตัวแอป Flask
    app = Flask(__name__)
    
    # 2. ตั้งค่า Database 
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # 2.1 ตั้งค่า JWT
    app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = int(os.environ.get('JWT_ACCESS_TOKEN_EXPIRES', 3600))

    # 3. ผูก Database และ JWT เข้ากับแอป
    db.init_app(app)
    jwt.init_app(app)
    
    # 3.1 ตั้งค่า JWT Callback สำหรับตรวจสอบ Token ที่ถูก Revoke
    @jwt.token_in_blocklist_loader
    def check_if_token_revoked(jwt_header, jwt_payload):
        from app.auth.models import TokenBlacklist
        jti = jwt_payload["jti"]
        token = TokenBlacklist.query.filter_by(jti=jti).first()
        return token is not None
    
    @jwt.revoked_token_loader
    def revoked_token_callback(jwt_header, jwt_payload):
        return jsonify({
            "error": "Token has been revoked",
            "message": "Please log in again"
        }), 401

    # 4. นำ Blueprint จากโฟลเดอร์ auth มาลงทะเบียน
    from app.auth.routes import auth_bp
    # ทริค: ใส่ url_prefix ทำให้ API เปลี่ยนเป็น /auth/register และ /auth/login ดูเป็นระเบียบขึ้น
    app.register_blueprint(auth_bp, url_prefix='/auth') 

    # 5. สร้างตารางอัตโนมัติ
    with app.app_context():
        db.create_all()

    return app