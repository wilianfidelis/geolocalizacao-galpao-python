from sql_alchemy import banco

class LeadsModel(banco.Model):
    __tablename__= 'leads'

    id = banco.Column(banco.Integer, primary_key=True)
    nome = banco.Column(banco.String(160))
    telefone = banco.Column(banco.String(30))
    cnpj = banco.Column(banco.String(25))
    email = banco.Column(banco.String(160))

    

    def __init__(self, nome, telefone, cnpj, email):
        self.nome = nome
        self.telefone = telefone
        self.cnpj = cnpj
        self.email = email
        
    def json(self):
        return {
            "nome": self.nome,
            "telefone": self.telefone,
            "cnpj": self.cnpj,
            "email": self.email
        }
    
    @classmethod
    def find_lead(cls,cnpj):
        lead = cls.query.filter_by(cnpj=cnpj).first()
        if lead:
            return lead
        return False
    
    def save_lead(self):
        banco.session.add(self)
        banco.session.commit()
