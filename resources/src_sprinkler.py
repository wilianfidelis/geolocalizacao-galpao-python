from flask_restful import Resource, reqparse, request
from models.sprinklers import SprinklerModel
from flask_jwt_extended import jwt_required

atributos = reqparse.RequestParser()
atributos.add_argument('nome', type=str, required=True, help="O campo 'nome' deve ser preenchido")



class SprinklerRegistro(Resource):
    #post
    @jwt_required()
    def post(self):
        dados = atributos.parse_args()
        sprinkler = SprinklerModel(**dados)
        try:
            sprinkler.save_sprinkler()
        except:
            return {"message": "Não foi possivel salvar. Internal Server Error"},500
        return sprinkler.json(),201
    
class Sprinklers(Resource):
    @classmethod
    @jwt_required()
    def get(cls):
        return {"sprinklers": [sprinkler.json() for sprinkler in SprinklerModel.query.all()]},200
    
class SprinklerDelet(Resource):    
    #delete
    @jwt_required()
    def delete(self,id):
        sprinkler = SprinklerModel.find_sprinkler(id)
        if sprinkler:
            try:
              sprinkler.delete_sprinkler()
            except Exception as error:
                return {"message": "Não foi possivel deletar o sprinkler selecionada\n "
                        "Erro: {}".format(error)}, 500
            return {'message': 'Sprinkler deletado.' }, 200
        return {"message":"Sprinkler não encontrado."}, 404
