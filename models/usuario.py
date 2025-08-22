from sql_alchemy import banco

class UserModel(banco.Model):
    __tablename__= 'usuarios'

    id = banco.Column(banco.Integer, primary_key=True)
    login = banco.Column(banco.String(40))
    senha = banco.Column(banco.String(40))
    foto = banco.Column(banco.String(30000))
    comissao = banco.Column(banco.Float(precision=2))
    nome = banco.Column(banco.String(160))
    cpf = banco.Column(banco.String(20))
    rg = banco.Column(banco.String(20))
    creci = banco.Column(banco.String(30))
    rua = banco.Column(banco.String(120))
    numero = banco.Column(banco.String(10))
    bairro = banco.Column(banco.String(60))
    cep = banco.Column(banco.String(10))
    cidade = banco.Column(banco.String(100))
    nivel_acesso = banco.Column(banco.String(30))
    telefone = banco.Column(banco.String(15))
    celular = banco.Column(banco.String(15))

    

    def __init__(self, login, senha, foto, comissao, nome, cpf, rg, creci,
                 rua,numero,bairro, cep, cidade, nivel_acesso, telefone, celular):
        self.login = login
        self.senha = senha
        self.foto = foto
        self.comissao = comissao
        self.nome = nome
        self.cpf = cpf
        self.rg = rg
        self.creci = creci
        self.rua = rua
        self.numero = numero
        self.bairro = bairro
        self.cep = cep
        self.cidade = cidade
        self.nivel_acesso = nivel_acesso
        self.telefone = telefone
        self.celular = celular
        
    def json(self):
        return {
            'id': self.id,
            'login': self.login,
            'comissao': self.comissao,
            'nome': self.nome,
            'cpf': self.cpf,
            'rg': self.rg,
            'creci': self.creci,
            'rua': self.rua,
            'numero': self.numero,
            'bairro': self.bairro,
            'cep': self.cep,
            'cidade': self.cidade,
            'nivel_acesso': self.nivel_acesso, 
            'telefone': self.telefone,
            'celular': self.celular,
            'foto': self.foto
        }
    
    @classmethod
    def find_user(cls,id):
        user = cls.query.filter_by(id=id).first()
        if user:
            return user
        return False
    
    def save_user(self):
        banco.session.add(self)
        banco.session.commit()

    @classmethod
    def find_by_login(cls,login):
        user = cls.query.filter_by(login=login).first()
        if user:
            return user
        return False
    
    def delete_user(self):
        banco.session.delete(self)
        banco.session.commit()  

    def update_usuario(self,login, senha, foto, comissao, nome, cpf, rg, creci,
                 rua,numero,bairro, cep, cidade, nivel_acesso, telefone, celular):
        self.login = login
        self.senha = senha
        self.foto = foto
        self.comissao = comissao
        self.nome = nome
        self.cpf = cpf
        self.rg = rg
        self.creci = creci
        self.rua = rua
        self.numero = numero
        self.bairro = bairro
        self.cep = cep
        self.cidade = cidade
        self.nivel_acesso = nivel_acesso
        self.telefone = telefone
        self.celular = celular