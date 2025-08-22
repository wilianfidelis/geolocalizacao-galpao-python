from flask_restful import Resource, reqparse
from models.fotos import FotoModel
from flask_jwt_extended import jwt_required

atributos = reqparse.RequestParser()
atributos.add_argument('id_anuncio', type=int, required=True, help="O campo 'id_anuncio' deve ser preenchido")
atributos.add_argument('foto', type=str, required=True, help="O campo 'foto' deve ser preenchido")
atributos.add_argument('label', type=str)
atributos.add_argument('destaque', type=bool)

class FotoDelete(Resource):
    #delete
    @jwt_required()
    def delete(self,id):
        foto = FotoModel.find_foto_id(id)
        if foto:
            try:
              foto.delete_foto()
            except:
                return {"message": "Não foi possivel deletar a foto selecionada"}, 500
            return {'message': 'Foto deletada.' }, 200
        return {"message":"Foto não encontrada."}, 404

class FotoRegistro(Resource):
    #post
    @jwt_required()
    def post(self):
        dados = atributos.parse_args()
        anuncio = FotoModel(**dados)
        try:
            anuncio.save_foto()
        except:
            return {"message": "Não foi possivel salvar a foto. Internal Server Error"},500
        return anuncio.json(),201
    
class Fotos(Resource):
    @classmethod
    @jwt_required()
    def get(cls, id_anuncio):
        return {"fotos": [foto.json() for foto in FotoModel.query.filter_by(id_anuncio=id_anuncio).all()]},200

class FotosSite(Resource):
    @classmethod
    def get(cls, id_anuncio):
        return {"fotos": [foto.json() for foto in FotoModel.query.filter_by(id_anuncio=id_anuncio).all()]},200
    
class FotosDestaque(Resource):
    @classmethod
    def get(cls, id_anuncio):
        foto = FotoModel.find_foto_id_destaque(id_anuncio)
        if foto:
            return foto.json(),200
        else:
            return {"menssagem": "Não foram encontrados dados com esse filtro"},404
    


