from flask_restful import Resource, reqparse, request
from models.anuncios import AnuncioModel
from flask_jwt_extended import jwt_required


class Anuncio(Resource):    
    argument = reqparse.RequestParser()
    argument.add_argument('titulo', type=str, required=True, help="O campo 'título' deve ser preenchido")
    argument.add_argument('descricao', type=str)
    argument.add_argument('cidade', type=str)
    argument.add_argument('cep', type=str)
    argument.add_argument('rua', type=str)
    argument.add_argument('bairro', type=str)
    argument.add_argument('estado', type=str)
    argument.add_argument('sobre', type=str)
    argument.add_argument('valor_aluguel_m', type=float)
    argument.add_argument('valor_iptu_m', type=float)
    argument.add_argument('valor_condominio_m', type=float)
    argument.add_argument('capacidade_piso', type=float)
    argument.add_argument('zoneamento', type=str)
    argument.add_argument('video', type=str)
    argument.add_argument('casa_bombeiros', type=str)
    argument.add_argument('avcb', type=str)
    argument.add_argument('sprinklers', type=str)
    argument.add_argument('nfpa', type=str)
    argument.add_argument('quimicos', type=str)
    argument.add_argument('portaria_24', type=str )
    argument.add_argument('portaria_blindada', type=str )
    argument.add_argument('clausura_acesso', type=str )
    argument.add_argument('pilot_seguranca', type=str )
    argument.add_argument('alarme_docas', type=str )
    argument.add_argument('perimetro_monitorado', type=str )
    argument.add_argument('cfts', type=str)
    argument.add_argument('seguranca_armada', type=str )
    argument.add_argument('garra_tigre', type=str )
    argument.add_argument('iluminacao', type=str )
    argument.add_argument('pe_direito', type=str, required=True)
    argument.add_argument('vao_entre_colunas', type=float) 
    argument.add_argument('portas_docas', type=int) 
    argument.add_argument('vagas_caminhao_exclusiva', type=int)
    argument.add_argument('porta_paletes', type=str)
    argument.add_argument('certificacao', type=str)
    argument.add_argument('patio_rotativo', type=str )
    argument.add_argument('patio_fixo', type=str )
    argument.add_argument('restaurante', type=str )
    argument.add_argument('refeitorio', type=str )
    argument.add_argument('auditorio', type=str )
    argument.add_argument('sala_reuniao', type=str )
    argument.add_argument('enfermaria', type=str )
    argument.add_argument('casa_motorista', type=str )
    argument.add_argument('gerador_energia', type=str )
    argument.add_argument('cabine_primaria', type=str )
    argument.add_argument('energia_nemerico', type=str )
    argument.add_argument('agua_opcoes', type=str)
    argument.add_argument('horario_funcionamento', type=str)
    argument.add_argument('internet', type=str )
    argument.add_argument('heliponto', type=str )
    argument.add_argument('rota_aviao', type=str)
    argument.add_argument('agua_chuca', type=str)
    argument.add_argument('camara_fria', type=str )
    argument.add_argument('refrigerado', type=str )
    argument.add_argument('climatizado', type=str )
    argument.add_argument('ponte_rolante', type=str)
    argument.add_argument('portico', type=str)
    argument.add_argument('balanca_rodoviaria', type=str)
    argument.add_argument('gerador_modulo', type=str)
    argument.add_argument('linhas_onibus', type=str)
    argument.add_argument('base_policia', type=str)
    argument.add_argument('base_bombeiros', type=str)
    argument.add_argument('hospitais', type=str)
    argument.add_argument('laudos_ambientais', type=str)
    argument.add_argument('anvisa', type=str)
    argument.add_argument('status', type=str )#campo apra indicar se esta locado ou não 
    argument.add_argument('ativo', type=str )
    argument.add_argument('tipo', type=str )
    argument.add_argument('latitude', type=str )
    argument.add_argument('longitude', type=str )
    #get
    @jwt_required()
    def get(self, id):
        anuncio = AnuncioModel.find_anuncio(id)
        if anuncio:
            return anuncio.json()
        return {'message': 'Anúncio não encontrado'}, 404
    
    #put
    @jwt_required()
    def put(self, id):
        dados = Anuncio.argument.parse_args()
        #novo_hotel = {'hotel_id': id, **dados}
        anuncio_encontrado = AnuncioModel.find_anuncio(id)        
        if anuncio_encontrado: 
            anuncio_encontrado.update_anuncio(**dados)
            anuncio_encontrado.save_anuncio()
            return anuncio_encontrado.json(), 200        
        return {"message": "Anúncio não encontrado"}, 404
    
    #delete
    @jwt_required()
    def delete(self,id):
        anuncio_encontrado = AnuncioModel.find_anuncio(id)
        if anuncio_encontrado:
            try:
                anuncio_encontrado.delete_anuncio()
            except:
                return {"message": "Não foi possivel deletar o anuncio"}, 500
            return {'message': 'Anúncio deletado.' }, 204
        return {"message":"Anúncio não encontrado."}, 404

class AnuncioRegistro(Resource):
    argument = reqparse.RequestParser()
    argument.add_argument('titulo', type=str, required=True, help="O campo 'título' deve ser preenchido")
    argument.add_argument('descricao', type=str)
    argument.add_argument('cidade', type=str)
    argument.add_argument('cep', type=str)
    argument.add_argument('rua', type=str)
    argument.add_argument('bairro', type=str)
    argument.add_argument('estado', type=str)
    argument.add_argument('sobre', type=str)
    argument.add_argument('valor_aluguel_m', type=float)
    argument.add_argument('valor_iptu_m', type=float)
    argument.add_argument('valor_condominio_m', type=float)
    argument.add_argument('capacidade_piso', type=float)
    argument.add_argument('zoneamento', type=str)
    argument.add_argument('video', type=str)
    argument.add_argument('casa_bombeiros', type=str)
    argument.add_argument('avcb', type=str)
    argument.add_argument('sprinklers', type=str)
    argument.add_argument('nfpa', type=str)
    argument.add_argument('quimicos', type=str)
    argument.add_argument('portaria_24', type=str )
    argument.add_argument('portaria_blindada', type=str )
    argument.add_argument('clausura_acesso', type=str )
    argument.add_argument('pilot_seguranca', type=str )
    argument.add_argument('alarme_docas', type=str )
    argument.add_argument('perimetro_monitorado', type=str )
    argument.add_argument('cfts', type=str)
    argument.add_argument('seguranca_armada', type=str )
    argument.add_argument('garra_tigre', type=str )
    argument.add_argument('iluminacao', type=str )
    argument.add_argument('pe_direito', type=str, required=True)
    argument.add_argument('vao_entre_colunas', type=float) 
    argument.add_argument('portas_docas', type=int) 
    argument.add_argument('vagas_caminhao_exclusiva', type=int)
    argument.add_argument('porta_paletes', type=str)
    argument.add_argument('certificacao', type=str)
    argument.add_argument('patio_rotativo', type=str )
    argument.add_argument('patio_fixo', type=str )
    argument.add_argument('restaurante', type=str )
    argument.add_argument('refeitorio', type=str )
    argument.add_argument('auditorio', type=str )
    argument.add_argument('sala_reuniao', type=str )
    argument.add_argument('enfermaria', type=str )
    argument.add_argument('casa_motorista', type=str )
    argument.add_argument('gerador_energia', type=str )
    argument.add_argument('cabine_primaria', type=str )
    argument.add_argument('energia_nemerico', type=str )
    argument.add_argument('agua_opcoes', type=str)
    argument.add_argument('horario_funcionamento', type=str)
    argument.add_argument('internet', type=str )
    argument.add_argument('heliponto', type=str )
    argument.add_argument('rota_aviao', type=str)
    argument.add_argument('agua_chuca', type=str)
    argument.add_argument('camara_fria', type=str )
    argument.add_argument('refrigerado', type=str )
    argument.add_argument('climatizado', type=str )
    argument.add_argument('ponte_rolante', type=str)
    argument.add_argument('portico', type=str)
    argument.add_argument('balanca_rodoviaria', type=str)
    argument.add_argument('gerador_modulo', type=str)
    argument.add_argument('linhas_onibus', type=str)
    argument.add_argument('base_policia', type=str)
    argument.add_argument('base_bombeiros', type=str)
    argument.add_argument('hospitais', type=str)
    argument.add_argument('laudos_ambientais', type=str)
    argument.add_argument('anvisa', type=str)
    argument.add_argument('status', type=str )#campo apra indicar se esta locado ou não 
    argument.add_argument('ativo', type=str )
    argument.add_argument('tipo', type=str )
    argument.add_argument('latitude', type=str )
    argument.add_argument('longitude', type=str )
    #post
    @jwt_required()
    def post(self):
        dados = Anuncio.argument.parse_args()
        anuncio = AnuncioModel(**dados)
        try:
            anuncio.save_anuncio()
        except Exception as error :
                return {"message": "Não foi possivel gravar novo anúncio.\n "
                        "Erro: {}.".format(error)}                
        return anuncio.json(),201
    
class Anuncios(Resource):
    @classmethod
    @jwt_required()
    def get(cls):
        return {"anuncios": [anuncio.json() for anuncio in AnuncioModel.query.all()]},200

class AnunciosSite(Resource):
    @classmethod
    def get(cls):
        return {"anuncios": [anuncio.json() for anuncio in AnuncioModel.query.all()]},200
    
class AnuncioSiteId(Resource):
    @classmethod
    def get(cls, id):
        anuncio = AnuncioModel.find_anuncio(id)
        if anuncio:
            return anuncio.json(),200
        return {'message': 'Anúncio não encontrado'}, 404

class AnuncioCidadeTipo(Resource):
    def get(self):
        cidade = request.args.get("cidade")
        tipo = request.args.get("tipo")
        anuncios = AnuncioModel.query.filter_by(cidade=cidade, tipo=tipo)
        if anuncios:
            return {"anuncios": [anuncio.json() for anuncio in anuncios ]}
        return {"message": "Não foram encontrados anuncios com este filtro"},404