from sql_alchemy import banco

class PlantaModel(banco.Model):
    __tablename__= 'plantas'

    id = banco.Column(banco.Integer, primary_key=True)
    id_anuncio = banco.Column(banco.Integer, banco.ForeignKey('plantas.id'))
    arquivo = banco.Column(banco.Text)

    def __init__(self, id_anuncio, arquivo):
        self.id_anuncio = id_anuncio
        self.arquivo = arquivo
        
    def json(self):
        return { 
            'id': self.id,
            'id_anuncio': self.id_anuncio, 
            'arquivo': self.arquivo,
        }
    
    @classmethod
    def find_arquivo(cls,id_anuncio):
        arquivo = cls.query.filter_by(id_anuncio=id_anuncio).all()
        if arquivo:
            return arquivo
        return False
    
    def save_arrquivo(self):
        banco.session.add(self)
        banco.session.commit()
    
    def delete_arquivo(self):
        banco.session.delete(self)
        banco.session.commit()