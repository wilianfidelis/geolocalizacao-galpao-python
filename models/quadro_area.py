from sql_alchemy import banco

class QuadroAreasModel(banco.Model):
    __tablename__= 'quadro_areas'

    id = banco.Column(banco.Integer, primary_key=True)
    id_anuncio = banco.Column(banco.Integer)
    modulo = banco.Column(banco.String(50))
    piso_industrial = banco.Column(banco.Float(precision=2))
    recepcao = banco.Column(banco.Float(precision=2))
    docas = banco.Column(banco.Float(precision=2))
    abl_total = banco.Column(banco.Float(precision=2))
    marquise = banco.Column(banco.Float(precision=2))
    mesanino = banco.Column(banco.Float(precision=2))
    vagas_auto = banco.Column(banco.Integer())
    locado = banco.Column(banco.Boolean())

    def __init__(self, id_anuncio, modulo, piso_industrial, recepcao, docas, abl_total, marquise, mesanino, vagas_auto, locado):
        self.id_anuncio = id_anuncio
        self.modulo = modulo
        self.piso_industrial = piso_industrial
        self.recepcao = recepcao
        self.docas = docas
        self.abl_total = abl_total
        self.marquise = marquise
        self.mesanino = mesanino
        self.vagas_auto = vagas_auto
        self.locado = locado
        


    def json(self):
        return { 
            'id': self.id,
            'id_anuncio': self.id_anuncio, 
            'modulo': self.modulo,
            'piso_industrial': self.piso_industrial,
            'recepcao': self.recepcao,
            'docas': self.docas,
            'abl_total': self.abl_total,
            'marquise': self.marquise,
            'mesanino': self.mesanino,
            'vagas_auto': self.vagas_auto,
            'locado': self.locado
        }
    
    @classmethod
    def find_quadro_areas(cls,id_anuncio):
        quadros_areas = cls.query.filter_by(id_anuncio=id_anuncio).all()
        if quadros_areas:
            return {"quadros_areas": [quadro_area.json() for quadro_area in quadros_areas]}
        return False
    
    def save_quadro_area(self):
        banco.session.add(self)
        banco.session.commit()
    
    def delete_quadro_area(self):
        banco.session.delete(self)
        banco.session.commit()

    
    @classmethod
    def find_quadro_area_id(cls,id):
        foto = cls.query.filter_by(id=id).first()
        if foto:
            return foto
        return False

    def update_quadro(self, id_anuncio, modulo, piso_industrial, recepcao, docas, abl_total, marquise, mesanino, vagas_auto, locado):
        self.id_anuncio = id_anuncio
        self.modulo = modulo
        self.piso_industrial = piso_industrial
        self.recepcao = recepcao
        self.docas = docas
        self.abl_total = abl_total
        self.marquise = marquise
        self.mesanino = mesanino
        self.vagas_auto = vagas_auto
        self.locado = locado
    