from sql_alchemy import banco

class SprinklerModel(banco.Model):
    __tablename__= 'sprinklers'

    id = banco.Column(banco.Integer, primary_key=True)
    nome = banco.Column(banco.String(50))

    def __init__(self, nome):
        self.nome = nome
        


    def json(self):
        return { 
            'id': self.id,
            'nome': self.nome
        }
    
    @classmethod
    def find_sprinklers(cls):
        sprinklers = cls.query.all()
        if sprinklers:
            return {"sprinklers": [sprinkler.json() for sprinkler in sprinklers]}
        return False
    
    @classmethod
    def find_sprinkler(cls, id):
        sprinkler = cls.query.filter_by(id=id).first()
        if sprinkler:
            return sprinkler
        return False
    
    def save_sprinkler(self):
        banco.session.add(self)
        banco.session.commit()
    
    def delete_sprinkler(self):
        banco.session.delete(self)
        banco.session.commit()