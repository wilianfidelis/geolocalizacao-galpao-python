from flask_restful import Resource, reqparse, request
from models.quadro_area import QuadroAreasModel
from flask_jwt_extended import jwt_required

atributos = reqparse.RequestParser()
atributos.add_argument('id_anuncio', type=int, required=True, help="O campo 'id_anuncio' deve ser preenchido")
atributos.add_argument('modulo', type=str, required=True, help="O campo 'foto' deve ser preenchido")
atributos.add_argument('piso_industrial', type=float, required=True, help="O campo 'piso industrial' deve ser preenchido")
atributos.add_argument('recepcao', type=float, required=True, help="O campo 'recepção' deve ser preenchido")
atributos.add_argument('docas', type=float, required=True, help="O campo 'docas' deve ser preenchido")
atributos.add_argument('abl_total', type=float, required=True, help="O campo 'abl total' deve ser preenchido")
atributos.add_argument('marquise', type=float, required=True, help="O campo 'marquise' deve ser preenchido")
atributos.add_argument('mesanino', type=float, required=True, help="O campo 'mesanino' deve ser preenchido")
atributos.add_argument('vagas_auto', type=int, required=True, help="O campo 'vagas auto' deve ser preenchido")
atributos.add_argument('locado', type=bool)


class QuadroAreasDelete(Resource):
    #delete
    @jwt_required()
    def delete(self,id):
        quadro = QuadroAreasModel.find_quadro_area_id(id)
        if quadro:
            try:
              quadro.delete_quadro_area()
            except:
                return {"message": "Não foi possivel deletar o quadro de área selecionado"}, 500
            return {'message': 'Quadro de área deletado.' }, 200
        return {"message":"Quadro de área não encontrado."}, 404

class QuadroAreaRegistro(Resource):
    #post
    @jwt_required()
    def post(self):
        dados = atributos.parse_args()
        quadro = QuadroAreasModel(**dados)
        try:
            quadro.save_quadro_area()
        except:
            return {"message": "Não foi possivel salvar a foto. Internal Server Error"},500
        return quadro.json(),201
    
class QuadroAreas(Resource):
    @classmethod
    @jwt_required()
    def get(cls, id_anuncio):
        return {"quadro_areas": [quadro.json() for quadro in QuadroAreasModel.query.filter_by(id_anuncio=id_anuncio).all()]},200

class QuadroAreasSite(Resource):
    @classmethod
    def get(cls, id_anuncio):
        return {"quadro_areas": [quadro.json() for quadro in QuadroAreasModel.query.filter_by(id_anuncio=id_anuncio).all()]},200


class QuadroAreasAlterar(Resource):
    #put
    @jwt_required()
    def put(self, id):
        dados = atributos.parse_args()
        quadro = QuadroAreasModel.find_quadro_area_id(id)
        if quadro:
            try:
                quadro.update_quadro(**dados)
                quadro.save_quadro_area()
            except Exception as error :
                return {"message": "Não foi possivel alterar o quadro.\n "
                                   "Erro: {}.".format(error)}
            return quadro.json(), 200
        return {"message":"Negócio não encontrado"}, 404
