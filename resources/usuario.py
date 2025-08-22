from flask_restful import Resource, reqparse
from models.usuario import UserModel
from flask_jwt_extended import create_access_token, jwt_required
from blacklist import BLACKLIST


atributos = reqparse.RequestParser()
atributos.add_argument('login', type=str, help="O campo login não pode estar em branco")
atributos.add_argument('senha', type=str, help="O campo senha não pode estar em branco")
atributos.add_argument('foto', type=str )
atributos.add_argument('comissao', type=float)
atributos.add_argument('nome', type=str, help="O campo 'nome' não pode estar em branco")
atributos.add_argument('cpf', type=str)
atributos.add_argument('rg', type=str)
atributos.add_argument('creci', type=str)
atributos.add_argument('rua', type=str)
atributos.add_argument('numero', type=str)
atributos.add_argument('bairro', type=str)
atributos.add_argument('cep', type=str)
atributos.add_argument('cidade', type=str)
atributos.add_argument('nivel_acesso', type=str, help="O campo 'nivel_acesso' não pode estar em branco")
atributos.add_argument('telefone', type=str)
atributos.add_argument('celular', type=str)

    
class User(Resource):
    # /usuarios/{user_id}  
    @jwt_required()      
    def get(self, id):
        usuario = UserModel.find_user(id)
        if usuario:
            return usuario.json()
        return {'message': 'User not found'}, 404

    @jwt_required()
    def delete(self,id):
        usuario = UserModel.find_user(id)
        if usuario:
            try:
              usuario.delete_user()
            except:
                return {"message": "não foi possivel deletar o hotel"}, 500
            return {'message': 'User deleted.' }
        return {"message":"User not found."}, 404

    @jwt_required()
    def put(self, id):
        dados = atributos.parse_args()
        #novo_hotel = {'hotel_id': id, **dados}
        usuario_encontrado = UserModel.find_user(id)        
        if usuario_encontrado: 
            usuario_encontrado.update_usuario(**dados)
            usuario_encontrado.save_user()
            return usuario_encontrado.json(), 200        
        return {"message":"Usuário não existe"}, 404    
    
class UserRegister(Resource):
    @jwt_required()
    def post(self):
        dados = atributos.parse_args()

        if UserModel.find_by_login(dados['login']):
            return {"message": "O login '{}' ja esta cadastrado".format(dados['login'])}

        user = UserModel(**dados)
        user.save_user()
        return{"message": "Usuário criado com sucesso"},201
    
class UserLogin(Resource):
    
    @classmethod
    def post(cls):
        dados = atributos.parse_args()
        user = UserModel.find_by_login(dados['login']) 
        if user and user.senha == dados['senha']:
            token_de_acesso = create_access_token(identity=user.id, )
            return {"access_token": token_de_acesso}, 200
        return {"message": "The username or password is incorrect."}, 401
    
class UserLogout(Resource):
    @jwt_required
    def post(self):
        #jwt_id = get_jwt() 
        #BLACKLIST.add(jwt_id)
        return{"message": "Logged out successfully!"},200

class UserAll(Resource):
    @classmethod
    @jwt_required()
    def get(self):
        return {"usuarios": [usuario.json() for usuario in UserModel.query.all()]}