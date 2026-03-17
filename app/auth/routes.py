from flask import Blueprint
from flask_jwt_extended import jwt_required
from app.auth import controllers

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/')
def home():
    return controllers.home()

@auth_bp.route('/register', methods=['POST'])
def register():
    return controllers.register()

@auth_bp.route('/login', methods=['POST'])
def login():
    return controllers.login()

@auth_bp.route('/profile', methods=['GET'])
@jwt_required()
def profile():
    return controllers.get_profile()

@auth_bp.route('/verify', methods=['GET'])
@jwt_required()
def verify():
    return controllers.verify_token()

@auth_bp.route('/logout', methods=['POST'])
@jwt_required()
def logout():
    return controllers.logout()