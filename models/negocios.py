from sql_alchemy import banco

class NegocioModel(banco.Model):
    __tablename__= 'negocios'

    id = banco.Column(banco.Integer, primary_key=True)
    corretor = banco.Column(banco.Integer)
    contato = banco.Column(banco.Integer)
    nome_contato = banco.Column(banco.String(160))
    telefone_contato = banco.Column(banco.String(20))
    email_contato = banco.Column(banco.String(100))
    anuncio = banco.Column(banco.Integer)
    nome_anuncio = banco.Column(banco.String(160))
    valor = banco.Column(banco.Float(precision=2))
    status = banco.Column(banco.Integer)
    anotacoes = banco.Column(banco.Text)


    def __init__(self, corretor, contato, nome_contato, telefone_contato, email_contato, anuncio, nome_anuncio, valor,
                 status, anotacoes):
        self.corretor = corretor
        self.contato = contato
        self.nome_contato = nome_contato
        self.telefone_contato = telefone_contato
        self.email_contato = email_contato
        self.anuncio = anuncio
        self.nome_anuncio = nome_anuncio
        self.valor = valor
        self.status = status
        self.anotacoes = anotacoes        


    def json(self):
        return { 
            'id': self.id,
            'corretor': self.corretor,
            'contato': self.contato,
            'nome_contato': self.nome_contato,
            'telefone_contato': self.telefone_contato,
            'email_contato': self.email_contato,
            'anuncio': self.anuncio,
            'nome_anuncio': self.nome_anuncio,
            'valor': self.valor,
            'status': self.status,
            'anotacoes': self.anotacoes,
        }
    
    @classmethod
    def find_negocio_corretor(cls,corretor):
        negocios = cls.query.filter_by(corretor=corretor).all()
        if negocios:
            return {"negocios": [negocio.json() for negocio in negocios]}
        return False
    

    @classmethod
    def find_negocio(cls,id):
        negocio = cls.query.filter_by(id=id).first()
        if negocio:
            return negocio
        return False
    
    def save_negocio(self):
        banco.session.add(self)
        banco.session.commit()
    
    def delete_negocio(self):
        banco.session.delete(self)
        banco.session.commit()
    
    
    def update_negocio(self, corretor, contato, nome_contato, telefone_contato, email_contato, anuncio, nome_anuncio, valor,
                    status, anotacoes):
        self.corretor = corretor
        self.contato = contato
        self.nome_contato = nome_contato
        self.telefone_contato = telefone_contato
        self.email_contato = email_contato
        self.anuncio = anuncio
        self.nome_anuncio = nome_anuncio
        self.valor = valor
        self.status = status
        self.anotacoes = anotacoes  
    
