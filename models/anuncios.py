from sql_alchemy import banco, SQLAlchemy
from models.fotos import FotoModel

class AnuncioModel(banco.Model):
    __tablename__= 'anuncios'

    id = banco.Column(banco.Integer, primary_key=True)
    titulo = banco.Column(banco.String(200))
    descricao = banco.Column(banco.String(10000))
    cidade = banco.Column(banco.String(100))
    cep = banco.Column(banco.String(10))
    rua = banco.Column(banco.String(160))
    bairro = banco.Column(banco.String(160))
    estado = banco.Column(banco.String(50))
    sobre = banco.Column(banco.String(10000))
    valor_aluguel_m = banco.Column(banco.Float(precision=2))
    valor_iptu_m = banco.Column(banco.Float(precision=2), default=0)
    valor_condominio_m = banco.Column(banco.Float(precision=2), default=0) 
    capacidade_piso = banco.Column(banco.Float(precision=2))
    zoneamento = banco.Column(banco.String(150))
    video = banco.Column(banco.String(500))
    casa_bombeiros = banco.Column(banco.String(3))
    avcb = banco.Column(banco.String(3))
    sprinklers = banco.Column(banco.String(150))
    nfpa = banco.Column(banco.String(3))
    quimicos = banco.Column(banco.String(3))
    portaria_24 = banco.Column(banco.String(3))
    portaria_blindada = banco.Column(banco.String(3))
    clausura_acesso = banco.Column(banco.String(3))
    pilot_seguranca = banco.Column(banco.String(3))
    alarme_docas = banco.Column(banco.String(3))
    perimetro_monitorado = banco.Column(banco.String(3))
    cfts = banco.Column(banco.String(3))
    seguranca_armada = banco.Column(banco.String(3))
    garra_tigre = banco.Column(banco.String(3))
    iluminacao = banco.Column(banco.String(150))
    pe_direito = banco.Column(banco.String(10))
    vao_entre_colunas = banco.Column(banco.String(20))
    portas_docas = banco.Column(banco.Integer())
    vagas_caminhao_exclusiva = banco.Column(banco.String(10))
    porta_paletes = banco.Column(banco.String(10))
    certificacao = banco.Column(banco.String(50))
    patio_rotativo = banco.Column(banco.String(20))
    patio_fixo = banco.Column(banco.String(20))
    restaurante = banco.Column(banco.String(3))
    refeitorio = banco.Column(banco.String(3))
    auditorio = banco.Column(banco.String(3))
    sala_reuniao = banco.Column(banco.String(3))
    enfermaria = banco.Column(banco.String(3))
    casa_motorista = banco.Column(banco.String(3))
    gerador_energia = banco.Column(banco.String(3))
    cabine_primaria = banco.Column(banco.String(3))
    energia_nemerico = banco.Column(banco.String(160))
    agua_opcoes = banco.Column(banco.String(30))
    horario_funcionamento = banco.Column(banco.String(30))
    internet = banco.Column(banco.String(3))
    heliponto = banco.Column(banco.String(3))
    rota_aviao = banco.Column(banco.String(30))
    agua_chuca = banco.Column(banco.String(50))
    camara_fria = banco.Column(banco.String(3))
    refrigerado = banco.Column(banco.String(3))
    climatizado = banco.Column(banco.String(3))
    ponte_rolante = banco.Column(banco.String(50))
    portico = banco.Column(banco.String(3))
    balanca_rodoviaria = banco.Column(banco.String(50))
    gerador_modulo = banco.Column(banco.String(50))
    linhas_onibus = banco.Column(banco.String(10))
    base_policia = banco.Column(banco.String(50))
    base_bombeiros = banco.Column(banco.String(50))
    hospitais = banco.Column(banco.String(50))
    laudos_ambientais = banco.Column(banco.String(50))
    anvisa = banco.Column(banco.String(50))
    status = banco.Column(banco.String(50))
    ativo = banco.Column(banco.String(3))
    tipo = banco.Column(banco.String(30))
    latitude = banco.Column(banco.String(30))
    longitude = banco.Column(banco.String(30))


    def __init__(self, titulo,descricao, cidade, cep, rua, bairro, estado, sobre, valor_aluguel_m, valor_condominio_m, valor_iptu_m, capacidade_piso, zoneamento, video,
                casa_bombeiros, avcb, sprinklers, nfpa, quimicos, portaria_24, portaria_blindada, clausura_acesso, pilot_seguranca, alarme_docas,perimetro_monitorado,
                cfts, seguranca_armada, garra_tigre, iluminacao, pe_direito, vao_entre_colunas, portas_docas, vagas_caminhao_exclusiva, porta_paletes, certificacao,
                patio_rotativo, patio_fixo, restaurante, refeitorio, auditorio, sala_reuniao, enfermaria, casa_motorista, gerador_energia, cabine_primaria, energia_nemerico,
                agua_opcoes, horario_funcionamento, internet, heliponto, rota_aviao, agua_chuca, camara_fria, refrigerado, climatizado, ponte_rolante, portico, balanca_rodoviaria,
                gerador_modulo, linhas_onibus, base_policia, base_bombeiros, hospitais, laudos_ambientais, anvisa, status, ativo, tipo, latitude, longitude):
        self.titulo = titulo
        self.descricao = descricao
        self.cidade = cidade
        self.cep = cep
        self.rua = rua
        self.bairro = bairro
        self.estado = estado
        self.sobre = sobre
        self.valor_aluguel_m = valor_aluguel_m
        self.valor_condominio_m = valor_condominio_m
        self.valor_iptu_m = valor_iptu_m
        self.capacidade_piso = capacidade_piso
        self.zoneamento = zoneamento
        self.video = video
        self.casa_bombeiros = casa_bombeiros
        self.avcb = avcb
        self.sprinklers = sprinklers
        self.nfpa = nfpa
        self.quimicos = quimicos
        self.portaria_24 = portaria_24
        self.portaria_blindada = portaria_blindada
        self.clausura_acesso = clausura_acesso
        self.pilot_seguranca = pilot_seguranca
        self.alarme_docas = alarme_docas
        self.perimetro_monitorado = perimetro_monitorado
        self.cfts = cfts
        self.seguranca_armada = seguranca_armada
        self.garra_tigre = garra_tigre
        self.iluminacao = iluminacao
        self.pe_direito = pe_direito
        self.vao_entre_colunas = vao_entre_colunas
        self.portas_docas = portas_docas
        self.vagas_caminhao_exclusiva = vagas_caminhao_exclusiva
        self.porta_paletes = porta_paletes
        self.certificacao = certificacao
        self.patio_rotativo = patio_rotativo
        self.patio_fixo = patio_fixo
        self.restaurante = restaurante
        self.refeitorio = refeitorio
        self.auditorio = auditorio
        self.sala_reuniao = sala_reuniao
        self.enfermaria = enfermaria
        self.casa_motorista = casa_motorista
        self.gerador_energia = gerador_energia
        self.cabine_primaria = cabine_primaria
        self.energia_nemerico = energia_nemerico
        self.agua_opcoes = agua_opcoes
        self.horario_funcionamento  = horario_funcionamento 
        self.internet = internet
        self.heliponto = heliponto
        self.rota_aviao = rota_aviao
        self.agua_chuca = agua_chuca
        self.camara_fria = camara_fria
        self.refrigerado = refrigerado
        self.climatizado = climatizado
        self.ponte_rolante = ponte_rolante
        self.portico = portico
        self.balanca_rodoviaria =  balanca_rodoviaria
        self.gerador_modulo = gerador_modulo
        self.linhas_onibus = linhas_onibus
        self.base_policia = base_policia
        self.base_bombeiros = base_bombeiros
        self.hospitais = hospitais
        self.laudos_ambientais = laudos_ambientais
        self.anvisa = anvisa
        self.status = status
        self.ativo = ativo
        self.tipo = tipo
        self.latitude = latitude
        self.longitude = longitude


    def json(self):
        return { 
            'id': self.id,
            'titulo': self.titulo, 
            'descricao': self.descricao,
            'cidade': self.cidade,
            'cep': self.cep,
            'rua': self.rua,
            'bairro': self.bairro,
            'estado': self.estado,
            'sobre': self.sobre,
            'valor_aluguel_m': self.valor_aluguel_m,
            'valor_iptu_m': self.valor_iptu_m,
            'valor_condominio_m': self.valor_condominio_m,
            'capacidade_piso': self.capacidade_piso,
            'zoneamento': self.zoneamento,
            'video': self.video,
            'casa_bombeiros': self.casa_bombeiros,
            'avcb': self.avcb,
            'sprinklers': self.sprinklers,
            'nfpa': self.nfpa,
            'quimicos': self.quimicos,
            'portaria_24': self.portaria_24,
            'portaria_blindada': self.portaria_blindada,
            'clausura_acesso':  self.clausura_acesso,
            'pilot_seguranca': self.pilot_seguranca,
            'alarme_docas': self.alarme_docas,
            'perimetro_monitorado': self.perimetro_monitorado,
            'cfts': self.cfts,
            'seguranca_armada': self.seguranca_armada,
            'garra_tigre': self.garra_tigre, 
            'iluminacao': self.iluminacao,
            'pe_direito': self.pe_direito,
            'vao_entre_colunas': self.vao_entre_colunas,
            'portas_docas': self.portas_docas,
            'vagas_caminhao_exclusiva': self.vagas_caminhao_exclusiva,
            'porta_paletes': self.porta_paletes,
            'certificacao': self.certificacao,
            'patio_rotativo': self.patio_rotativo,
            'patio_fixo': self.patio_fixo,
            'restaurante': self.restaurante,
            'refeitorio': self.refeitorio,
            'auditorio': self.auditorio,
            'sala_reuniao': self.sala_reuniao,
            'enfermaria': self.enfermaria,
            'casa_motorista': self.casa_motorista,
            'gerador_energia': self.gerador_energia,
            'cabine_primaria': self.cabine_primaria,
            'energia_nemerico': self.energia_nemerico,
            'agua_opcoes': self.agua_opcoes,
            'horario_funcionamento ': self.horario_funcionamento,
            'internet': self.internet,
            'heliponto': self.heliponto,
            'rota_aviao': self.rota_aviao,
            'agua_chuca': self.agua_chuca,
            'camara_fria': self.camara_fria,
            'refrigerado': self.refrigerado,
            'climatizado': self.climatizado,
            'ponte_rolante': self.ponte_rolante, 
            'portico': self.portico,
            'balanca_rodoviaria': self.balanca_rodoviaria,
            'gerador_modulo': self.gerador_modulo, 
            'linhas_onibus': self.linhas_onibus,
            'base_policia': self.base_policia,
            'base_bombeiros': self.base_bombeiros,
            'hospitais': self.hospitais,
            'laudos_ambientais': self.laudos_ambientais,
            'anvisa': self.anvisa,
            'status': self.status,
            'ativo': self.ativo,
            'tipo' : self.tipo,
            'longitude' : self.longitude,
            'latitude': self.latitude
        }
    
    @classmethod
    def find_anuncio(cls,id):
        anuncio = cls.query.filter_by(id=id).first()
        if anuncio:
            return anuncio
        return False
    
    def save_anuncio(self):
        banco.session.add(self)
        banco.session.commit()

    def update_anuncio(self,titulo,descricao, cidade, cep, rua, bairro, estado, sobre, valor_aluguel_m,valor_condominio_m, valor_iptu_m, capacidade_piso, zoneamento, video,
                casa_bombeiros, avcb, sprinklers, nfpa, quimicos, portaria_24, portaria_blindada, clausura_acesso, pilot_seguranca, alarme_docas,perimetro_monitorado,
                cfts, seguranca_armada, garra_tigre, iluminacao, pe_direito, vao_entre_colunas, portas_docas, vagas_caminhao_exclusiva, porta_paletes, certificacao,
                patio_rotativo, patio_fixo, restaurante, refeitorio, auditorio, sala_reuniao, enfermaria, casa_motorista, gerador_energia, cabine_primaria, energia_nemerico,
                agua_opcoes, horario_funcionamento, internet, heliponto, rota_aviao, agua_chuca, camara_fria, refrigerado, climatizado, ponte_rolante, portico, balanca_rodoviaria,
                gerador_modulo, linhas_onibus, base_policia, base_bombeiros, hospitais, laudos_ambientais, anvisa, status, ativo, tipo, latitude, longitude):
        self.titulo = titulo
        self.descricao = descricao
        self.cidade = cidade
        self.cep = cep
        self.rua = rua
        self.bairro = bairro
        self.estado = estado
        self.sobre = sobre
        self.valor_aluguel_m = valor_aluguel_m
        self.valor_condominio_m = valor_condominio_m
        self.valor_iptu_m = valor_iptu_m
        self.capacidade_piso = capacidade_piso
        self.zoneamento = zoneamento
        self.video = video
        self.casa_bombeiros = casa_bombeiros
        self.avcb = avcb
        self.sprinklers = sprinklers
        self.nfpa = nfpa
        self.quimicos = quimicos
        self.portaria_24 = portaria_24
        self.portaria_blindada = portaria_blindada
        self.clausura_acesso = clausura_acesso
        self.pilot_seguranca = pilot_seguranca
        self.alarme_docas = alarme_docas
        self.perimetro_monitorado = perimetro_monitorado
        self.cfts = cfts
        self.seguranca_armada = seguranca_armada
        self.garra_tigre = garra_tigre
        self.iluminacao = iluminacao
        self.pe_direito = pe_direito
        self.vao_entre_colunas = vao_entre_colunas
        self.portas_docas = portas_docas
        self.vagas_caminhao_exclusiva = vagas_caminhao_exclusiva
        self.porta_paletes = porta_paletes
        self.certificacao = certificacao
        self.patio_rotativo = patio_rotativo
        self.patio_fixo = patio_fixo
        self.restaurante = restaurante
        self.refeitorio = refeitorio
        self.auditorio = auditorio
        self.sala_reuniao = sala_reuniao
        self.enfermaria = enfermaria
        self.casa_motorista = casa_motorista
        self.gerador_energia = gerador_energia
        self.cabine_primaria = cabine_primaria
        self.energia_nemerico = energia_nemerico
        self.agua_opcoes = agua_opcoes
        self.horario_funcionamento  = horario_funcionamento 
        self.internet = internet
        self.heliponto = heliponto
        self.rota_aviao = rota_aviao
        self.agua_chuca = agua_chuca
        self.camara_fria = camara_fria
        self.refrigerado = refrigerado
        self.climatizado = climatizado
        self.ponte_rolante = ponte_rolante
        self.portico = portico
        self.balanca_rodoviaria =  balanca_rodoviaria
        self.gerador_modulo = gerador_modulo
        self.linhas_onibus = linhas_onibus
        self.base_policia = base_policia
        self.base_bombeiros = base_bombeiros
        self.hospitais = hospitais
        self.laudos_ambientais = laudos_ambientais
        self.anvisa = anvisa
        self.status = status
        self.ativo = ativo
        self.tipo = tipo
        self.latitude = latitude
        self.longitude = longitude
    
    def delete_anuncio(self):
        banco.session.delete(self)
        banco.session.commit()

    def find_by_cidade_tipo(self, cidade, tipo):
        anuncios = self.query.filter_by(cidade=cidade, tipo=tipo).all()
        if anuncios:
            return {"anuncios": [anuncio.json() for anuncio in anuncios]}
        return False