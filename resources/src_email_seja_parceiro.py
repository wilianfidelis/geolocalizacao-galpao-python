from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
import smtplib
import mimetypes
import email.message
import email.mime.application
from flask_restful import Resource, reqparse, request
from flask_jwt_extended import jwt_required

atributos = reqparse.RequestParser()
atributos.add_argument('nome', type=str)
atributos.add_argument('email', type=str)
atributos.add_argument('telefone', type=str)


class EnviaEmailParceiro(Resource):
    def post(self):
        dados = atributos.parse_args()
        nome = dados['nome']
        email = dados['email']
        telefone = dados['telefone'] 

        corpo_email = f"""<html>
        <head>
        </head>
        <body style="display: flex; justify-content: center;">
        Novo interessado em ser corretor parceiro:
        <br>
        Nome: {nome}
        <br>
        Telefone: {telefone}
        <br>
        E-mail: {email}    
        </body>
        </html>            
        """
        
        msg = MIMEMultipart()
        msg['Subject'] = 'Novo interessado em ser corretor parceiro'
        msg['From'] = 'desenvolvedorkotar@gmail.com'
        msg['To'] = 'bauermann.dev@gmail.com'

        body = MIMEText(corpo_email, 'html')
        msg.attach(body)
        s = smtplib.SMTP('smtp.gmail.com: 587')
        s.starttls()
        s.login('desenvolvedorkotar@gmail.com', 'xrbvscitourndbju')
        s.sendmail('desenvolvedorkotar@gmail.com','bauermann1985@gmail.com', msg.as_string())
        s.quit()
        return {"mensagem": "E-mail enviado com sucesso"}, 200
