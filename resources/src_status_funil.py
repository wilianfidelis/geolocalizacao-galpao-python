from flask_restful import Resource, reqparse, request
from models.status_funil import StatusFunilModel
from flask_jwt_extended import jwt_required

atributos = reqparse.RequestParser()
atributos.add_argument('titulo', type=str, required=True, help="O campo 'nome' deve ser preenchido")
atributos.add_argument('posicao', type=int)
atributos.add_argument('cor', type=str)



class StatusFunilRegistro(Resource):
    #post
    @jwt_required()
    def post(self):
        dados = atributos.parse_args()
        status = StatusFunilModel(**dados)
        try:
            status.save_status_funil()
        except:
            return {"message": "Não foi possivel salvar. Internal Server Error"},500
        return status.json(),201
    
class Status(Resource): 
    #delete
    @jwt_required()
    def delete(self,id):
        status = StatusFunilModel.find_sprinkler(id)
        if status:
            try:
              return {"message": "fazer validação se tem negócios no status"}
            except Exception as error:
                return {"message": "Não foi possivel deletar o status selecionada\n "
                        "Erro: {}".format(error)}, 500
            return {'message': 'Status deletado.' }, 200
        return {"message":"Status não encontrado."}, 404
    
    @jwt_required()
    def put(self, id):
        dados = atributos.parse_args()
        status = StatusFunilModel.find_status_funil(id)
        if status: 
            status.update_status_funil(**dados)
            status.save_status_funil()
            return status.json()
        return {"message": "Status de funil não encontrado"}
    
class StatusFunil(Resource):
    @classmethod
    @jwt_required()
    def get(cls):
        return {"status": [status.json() for status in StatusFunilModel.query.all()]},200
