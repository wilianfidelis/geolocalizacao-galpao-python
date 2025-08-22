from flask_restful import Resource, reqparse, request
from models.agenda import AgendaModel
from flask_jwt_extended import jwt_required

atributos = reqparse.RequestParser()
atributos.add_argument('titulo', type=str, required=True, help="O campo 'titulo' deve ser preenchido")
atributos.add_argument('horario', type=str, required=True, help="O campo 'horario' deve ser preenchido")
atributos.add_argument('data', type=str, required=True, help="O campo 'data' deve ser preenchido")
atributos.add_argument('usuario', type=int)
atributos.add_argument('anuncio', type=int)
atributos.add_argument('nome_anuncio', type=str)
atributos.add_argument('cor', type=str)
atributos.add_argument('status', type=str)
atributos.add_argument('observacao', type=str)


class AgendaDelete(Resource):
    #delete
    @jwt_required()
    def delete(self,id):
        agenda = AgendaModel.find_agenda(id)
        if agenda:
            try:
              agenda.delete_agenda()
            except:
                return {"message": "Não foi possivel deletar o agendamento selecionada"}, 500
            return {'message': 'Agendatamento deletado.' }, 200
        return {"message":"Agendamento não encontrada."}, 404

#não precisa de autenticação para registrar uma agenda
class AgendaRegistroSite(Resource):
    #post
    def post(self):
        dados = atributos.parse_args()
        agenda = AgendaModel(**dados)
        try:
            agenda.save_agenda()
        except Exception as error:
            return {"message": "Não foi possivel salvar o agendamento. Internal Server Error\n"
                    "Erro: {}".format(error)},500
        return agenda.json(),201
    
#requer autenticação para registrar uma agenda
class AgendaRegistro(Resource):
    #post
    def post(self):
        dados = atributos.parse_args()
        agenda = AgendaModel(**dados)
        try:
            agenda.save_agenda()
        except:
            return {"message": "Não foi possivel salvar o agendamento. Internal Server Error"},500
        return agenda.json(),201

#filtra a agenda por data e usuario   
class AgendasUsuario(Resource):
    @classmethod
    @jwt_required()
    def get(cls):
        data = request.args.get("data")
        usuario = request.args.get("usuario")
        return {"agendas": [agenda.json() for agenda in AgendaModel.query.filter_by(data=data, usuario=usuario).all()]},200

#filtra agenda apenas pela data    
class Agendas(Resource):
    #post
    @classmethod
    @jwt_required()
    def get(cls):
        data = request.args.get("data")
        return {"agendas": [agenda.json() for agenda in AgendaModel.query.filter_by(data=data).all()]},200

class AgendaAlterar(Resource):    
    #put
    @jwt_required()
    def put(self, id):
        dados = atributos.parse_args()
        agenda = AgendaModel.find_agenda(id)        
        if agenda: 
            try:
                agenda.update_agenda(**dados)
                agenda.save_agenda()
            except Exception as error :
                return {"message": "Não foi possivel alterar agenda.\n "
                        "Erro: {}.".format(error)}                
            return agenda.json(), 200
        return {"message":"Agenda não encontrada"}, 404   

class AgendasUsuarioId(Resource):
    @classmethod
    @jwt_required()
    def get(cls, usuario):
        return {"agendas": [agenda.json() for agenda in AgendaModel.query.filter_by(usuario=usuario).all()]},200 
    

