from flask_restful import Resource, reqparse, request
from flask_jwt_extended import jwt_required

class teste_jwt(Resource):
    def get(self):
        auth_header = request.headers.get('Authorization', None)
        if not auth_header:
            return ({"msg": "Missing Authorization Header"}), 401

        # Verificar o formato do header
        parts = auth_header.split()
        if parts[0].lower() != 'bearer':
            return ({"msg": "Invalid Authorization Header"}), 401
        elif len(parts) == 1:
            return ({"msg": "Token not found"}), 401
        elif len(parts) > 2:
            return ({"msg": "Invalid Authorization Header"}), 401

        token = parts[1]
        return ({"msg": "JWT captured", "token": token}), 200