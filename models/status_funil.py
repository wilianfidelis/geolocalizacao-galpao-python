from sql_alchemy import banco

class StatusFunilModel(banco.Model):
    __tablename__= 'status_funil'

    id = banco.Column(banco.Integer, primary_key=True)
    titulo = banco.Column(banco.String(60))
    posicao = banco.Column(banco.Integer)
    cor = banco.Column(banco.String(60))


    def __init__(self, titulo, posicao, cor):
        self.titulo = titulo
        self.posicao = posicao
        self.cor = cor


    def json(self):
        return { 
            'id': self.id,
            'titulo': self.titulo, 
            'posicao': self.posicao,
            'cor': self.cor
        }
    
    @classmethod
    def find_status_funil(cls,id):
        status = cls.query.filter_by(id=id).first()
        if status:
            return status
        return False
    
    def save_status_funil(self):
        banco.session.add(self)
        banco.session.commit()
    
    def delete_status_funil(self):
        banco.session.delete(self)
        banco.session.commit()
    
    def update_status_funil(self, titulo, posicao, cor):
        self.titulo = titulo
        self.posicao = posicao
        self.cor = cor