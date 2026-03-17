from flask import request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity, get_jwt
from app.core.extensions import db
from app.auth.models import User, TokenBlacklist
import uuid


def home():
    return jsonify({"message": "Auth API is running in Professional Structure! 🛡️"})


def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "Missing username or password"}), 400

    if User.query.filter_by(username=username).first():
        return jsonify({"error": "Username already exists!"}), 400

    hashed_password = generate_password_hash(password)
    new_user = User(
        id=str(uuid.uuid4()),
        username=username,
        password_hash=hashed_password
    )
    
    db.session.add(new_user)
    db.session.commit()
    
    access_token = create_access_token(identity=username)
    
    return jsonify({
        "message": "User registered successfully!",
        "access_token": access_token,
        "username": username
    }), 201


def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    user = User.query.filter_by(username=username).first()

    if user and check_password_hash(user.password_hash, password):
        access_token = create_access_token(identity=username)
        return jsonify({
            "message": "Login successful!",
            "access_token": access_token,
            "username": username
        }), 200
    else:
        return jsonify({"error": "Invalid username or password"}), 401


@jwt_required()
def get_profile():
    current_user = get_jwt_identity()
    user = User.query.filter_by(username=current_user).first()
    
    if user:
        return jsonify({
            "username": user.username,
            "id": user.id
        }), 200
    else:
        return jsonify({"error": "User not found"}), 404


@jwt_required()
def verify_token():
    current_user = get_jwt_identity()
    return jsonify({
        "message": "Token is valid",
        "username": current_user
    }), 200


@jwt_required()
def logout():
    jti = get_jwt()["jti"]
    
    blacklisted_token = TokenBlacklist(
        id=str(uuid.uuid4()),
        jti=jti
    )
    db.session.add(blacklisted_token)
    db.session.commit()
    
    return jsonify({
        "message": "Successfully logged out"
    }), 200
