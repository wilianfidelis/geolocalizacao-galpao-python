from sql_alchemy import banco

class FotoModel(banco.Model):
    __tablename__= 'fotos'

    id = banco.Column(banco.Integer, primary_key=True)
    id_anuncio = banco.Column(banco.Integer, banco.ForeignKey('anuncios.id'))
    foto = banco.Column(banco.Text)
    label = banco.Column(banco.String(50))
    destaque = banco.Column(banco.Boolean())

    def __init__(self, id_anuncio, foto, label, destaque):
        self.id_anuncio = id_anuncio
        self.foto = foto
        self.label = label
        self.destaque = destaque      

    def json(self):
        return { 
            'id': self.id,
            'id_anuncio': self.id_anuncio, 
            'foto': self.foto,
            'label': self.label,
            'destaque': self.destaque
        }
    
    @classmethod
    def find_foto(cls,id_anuncio):
        fotos = cls.query.filter_by(id_anuncio=id_anuncio).all()
        if fotos:
            return {"fotos": [foto.json() for foto in fotos]}
        return False
    
    def save_foto(self):
        banco.session.add(self)
        banco.session.commit()
    
    def delete_foto(self):
        banco.session.delete(self)
        banco.session.commit()
    
    @classmethod
    def find_foto_id(cls,id):
        foto = cls.query.filter_by(id=id).first()
        if foto:
            return foto
        return False
    
    @classmethod
    def find_foto_id_destaque(cls,id_anuncio):
        foto = cls.query.filter_by(id_anuncio=id_anuncio, destaque=True).first()
        if foto:
            return foto
        return False