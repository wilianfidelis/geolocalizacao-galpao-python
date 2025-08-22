from flask_restful import Resource, reqparse, request
from models.negocios import NegocioModel
from flask_jwt_extended import jwt_required

atributos = reqparse.RequestParser()
atributos.add_argument('corretor', type=int)
atributos.add_argument('contato', type=int, required=True, help="O campo 'contato' deve ser preenchido")
atributos.add_argument('nome_contato', type=str, required=True, help="O campo 'nome contato' deve ser preenchido")
atributos.add_argument('telefone_contato', type=str)
atributos.add_argument('email_contato', type=str)
atributos.add_argument('anuncio', type=int, required=True, help="O campo 'anuncio' deve ser preenchido.")
atributos.add_argument('nome_anuncio', type=str, required=True, help="O campo 'nome anuncio' deve ser preenchido.")
atributos.add_argument('valor', type=str, required=True, help="O campo 'valor' deve ser preenchido.")
atributos.add_argument('status', type=int, required=True, help="O campo 'status' deve ser preenchido.")
atributos.add_argument('anotacoes', type=str)

class NegocioDelete(Resource):
    #delete
    @jwt_required()
    def delete(self,id):
        negocio = NegocioModel.find_negocio(id)
        if negocio:
            try:
              negocio.delete_negocio()
            except:
                return {"message": "Não foi possivel deletar o negócio selecionado"}, 500
            return {'message': 'Negócio deletado.' }, 200
        return {"message":"Negócio não encontrado."}, 404


class NegocioRegistro(Resource):
    #post
    def post(self):
        dados = atributos.parse_args()
        negocio = NegocioModel(**dados)
        try:
            negocio.save_negocio()
        except Exception as error:
            return {"message": "Não foi possivel salvar o negocio. Internal Server Error\n"
                    "Erro: {}".format(error)},500
        return negocio.json(),201
    
#filtra a agenda por data e usuario   
class NegocioCorretor(Resource):
    @classmethod
    @jwt_required()
    def get(cls, corretor):
        return {"negocios": [negocio.json() for negocio in NegocioModel.query.filter_by(corretor=corretor).all()]},200

class NegocioAlterar(Resource):    
    #put
    @jwt_required()
    def put(self, id):
        dados = atributos.parse_args()
        negocio = NegocioModel.find_negocio(id)        
        if negocio: 
            try:
                negocio.update_negocio(**dados)
                negocio.save_negocio()
            except Exception as error :
                return {"message": "Não foi possivel alterar o negócio.\n "
                        "Erro: {}.".format(error)}                
            return negocio.json(), 200
        return {"message":"Negócio não encontrado"}, 404    
    

