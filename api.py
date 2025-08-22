from flask import Flask, jsonify, send_from_directory
from flask_restful import Api
from resources.hotel import Hoteis, Hotel
from resources.usuario import User, UserRegister, UserLogin, UserLogout, UserAll
from resources.ola import Teste
from resources.src_anuncios import (
    Anuncio, Anuncios, AnuncioRegistro, AnunciosSite, AnuncioSiteId, AnuncioCidadeTipo
)
from resources.src_fotos import FotoRegistro, Fotos, FotosSite, FotoDelete, FotosDestaque
from resources.src_leads import Leads, LeadsRegister
from resources.src_quadro_areas import (
    QuadroAreasDelete, QuadroAreaRegistro, QuadroAreas, QuadroAreasSite, QuadroAreasAlterar
)
from resources.src_agenda import (
    AgendaRegistro, AgendaRegistroSite, AgendaDelete, Agendas, AgendasUsuario,
    AgendaAlterar, AgendasUsuarioId
)
from resources.src_sprinkler import SprinklerRegistro, Sprinklers, SprinklerDelet
from resources.src_status_funil import Status, StatusFunilRegistro, StatusFunil
from resources.src_negocios import NegocioAlterar, NegocioCorretor, NegocioDelete, NegocioRegistro
from resources.src_envia_email import EnviaPDFAnuncio
from resources.pdf import CriarPdf
from resources.src_captura_jwt import teste_jwt
from resources.src_planta import ArquivoDelete, ArquivoRegistro
from resources.src_email_seja_parceiro import EnviaEmailParceiro
from models.planta import PlantaModel
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from blacklist import BLACKLIST
import os
import ssl
from sql_alchemy import banco  # Certifique-se de que este caminho está correto

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:postgres@localhost:5432/kotar'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'DontTellAnyone'
app.config['JWT_BLACKLIST_ENABLED'] = True
app.config['PROPAGATE_EXCEPTIONS'] = True
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = 14400

banco.init_app(app)  # Inicialize o banco antes do uso

api = Api(app)
jwt = JWTManager(app)
CORS(app)

# Flag para inicialização do banco
banco_inicializado = False

@app.route('/')
def index():
    return '<h1>Bem-vindo à API da Kotar<h1>'

# Inicializa o banco antes da primeira requisição
@app.before_request
def inicializa_banco():
    global banco_inicializado
    if not banco_inicializado:
        with app.app_context():
            banco.create_all()
            banco_inicializado = True

@jwt.token_in_blocklist_loader
def verificar_blacklist(self, token):
    return token['jti'] in BLACKLIST

@jwt.revoked_token_loader
def token_de_acesso_revogado(jwt_header, jwt_payload):
    return jsonify({"message": "You have been logged out"}), 401

# Faz download do arquivo da planta
@app.route("/planta/download/<int:id_anuncio>", methods=["GET"])
def get(id_anuncio):
    file_record = PlantaModel.query.with_entities(PlantaModel.arquivo).filter_by(id_anuncio=id_anuncio).first()
    if file_record is None:
        return jsonify({"erro": "Arquivo não encontrado"}), 404

    try:
        return send_from_directory(
            directory='/run/media/bauermanndev/Novo volume/Estudos/Python/Udemy/RestApiFlask/Rest_Crud_Memoria/plantas',
            path=os.path.basename(file_record.arquivo),
            as_attachment=True
        ), 200
    except Exception as error:
        return jsonify({"erro": f"Erro ao fazer download do arquivo. Erro: {error}"}), 500

# Definição de rotas para recursos
api.add_resource(Hoteis, '/hoteis')
api.add_resource(Hotel, '/hoteis/<string:id>')
api.add_resource(User, '/cadastro/usuario/<int:id>')
api.add_resource(UserRegister, '/cadastro/usuario')
api.add_resource(UserLogin, '/login')
api.add_resource(UserLogout, '/logout')
api.add_resource(Teste, '/teste')
api.add_resource(UserAll, '/usuarios')
api.add_resource(Anuncio, '/anuncio/<int:id>')
api.add_resource(Anuncios, '/anuncios')
api.add_resource(AnuncioRegistro, '/cadastro/anuncio')
api.add_resource(AnunciosSite, '/anuncios-site')
api.add_resource(AnuncioSiteId, '/anuncio-site/<int:id>')
api.add_resource(AnuncioCidadeTipo, '/anuncios-site/buscar-cidade-tipo')
api.add_resource(FotoRegistro, '/cadastro/foto')
api.add_resource(Fotos, '/fotos/<int:id_anuncio>')
api.add_resource(FotosSite, '/fotos-site/<int:id_anuncio>')
api.add_resource(FotoDelete, '/foto/<int:id>')
api.add_resource(LeadsRegister, '/cadastro/lead')
api.add_resource(Leads, '/leads')
api.add_resource(QuadroAreasDelete, '/quadro-area/<int:id>')
api.add_resource(QuadroAreaRegistro, '/cadastro/quadro-area')
api.add_resource(QuadroAreas, '/quadro-areas/<int:id_anuncio>')
api.add_resource(QuadroAreasAlterar, '/quadro-areas/alterar/<int:id>')
api.add_resource(QuadroAreasSite, '/quadro-areas-site/<int:id_anuncio>')
api.add_resource(AgendaRegistro, '/agenda')
api.add_resource(AgendaRegistroSite, '/agenda-site')
api.add_resource(AgendaDelete, '/agenda/<int:id>')
api.add_resource(Agendas, '/agendas')
api.add_resource(AgendasUsuario, '/agendas-usuario')
api.add_resource(AgendaAlterar, '/agenda/<int:id>')
api.add_resource(AgendasUsuarioId, '/agendas/<int:usuario>')
api.add_resource(Sprinklers, '/sprinklers')
api.add_resource(SprinklerRegistro, '/cadastro/sprinkler')
api.add_resource(SprinklerDelet, '/sprinkler/<int:id>')
api.add_resource(StatusFunilRegistro, '/cadastro/funil')
api.add_resource(StatusFunil, '/funil')
api.add_resource(Status, '/funil/<int:id>')
api.add_resource(NegocioRegistro, '/cadastro/negocio')
api.add_resource(NegocioAlterar, '/negocio/<int:id>')
api.add_resource(NegocioCorretor, '/negocios/corretor/<int:corretor>')
api.add_resource(NegocioDelete, '/negocio/<int:id>')
api.add_resource(FotosDestaque, '/foto/destaque/<int:id_anuncio>')
api.add_resource(EnviaPDFAnuncio, '/pdf_email')
api.add_resource(ArquivoDelete, '/planta/<int:id>')
api.add_resource(ArquivoRegistro, '/planta')
api.add_resource(EnviaEmailParceiro, '/parceiro')
api.add_resource(CriarPdf, '/teste-pdf')
api.add_resource(teste_jwt, '/teste-jwt')

if __name__ == '__main__':
    app.run(debug=True)
