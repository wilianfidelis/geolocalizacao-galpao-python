from sql_alchemy import banco

class AgendaModel(banco.Model):
    __tablename__= 'agenda'

    id = banco.Column(banco.Integer, primary_key=True)
    titulo = banco.Column(banco.String(60))
    horario = banco.Column(banco.String(10))
    data = banco.Column(banco.String(15))
    usuario = banco.Column(banco.Integer)
    anuncio = banco.Column(banco.Integer)
    nome_anuncio = banco.Column(banco.String(160))
    cor = banco.Column(banco.String(50))
    status = banco.Column(banco.String(50))
    observacao = banco.Column(banco.String(1500))


    def __init__(self, titulo, horario, data, usuario, anuncio, nome_anuncio, cor, status, observacao):
        self.titulo = titulo
        self.horario = horario
        self.data = data
        self.usuario = usuario
        self.anuncio = anuncio
        self.nome_anuncio = nome_anuncio
        self.cor = cor
        self.status = status
        self.observacao = observacao


    def json(self):
        return { 
            'id': self.id,
            'titulo': self.titulo, 
            'horario': self.horario,
            'data': self.data,
            'usuario': self.usuario,
            'anuncio': self.anuncio,
            'nome_anuncio': self.nome_anuncio,
            'cor': self.cor,
            'status': self.status,
            'observacao': self.observacao
        }
    
    @classmethod
    def find_agenda_data(cls,data):
        agendas = cls.query.filter_by(data=data).all()
        if agendas:
            return {"agendas": [agenda.json() for agenda in agendas]}
        return False
    
    def save_agenda(self):
        banco.session.add(self)
        banco.session.commit()
    
    def delete_agenda(self):
        banco.session.delete(self)
        banco.session.commit()

    
    @classmethod
    def find_agenda_usuario(cls,data, usuario):
        agendas = cls.query.filter_by(data=data, usuario=usuario).first()
        if agendas:
            return {"agendas": [agenda.json() for agenda in agendas]}
        return False
    
    @classmethod
    def find_agenda(cls,id):
        agenda = cls.query.filter_by(id=id).first()
        if agenda:
            return agenda
        return False
    
    def update_agenda(self, titulo, horario, data, usuario, anuncio, nome_anuncio,cor, status, observacao):
        self.titulo = titulo
        self.horario = horario
        self.data = data
        self.usuario = usuario
        self.anuncio = anuncio
        self.nome_anuncio = nome_anuncio
        self.cor = cor
        self.status = status
        self.observacao = observacao

    
