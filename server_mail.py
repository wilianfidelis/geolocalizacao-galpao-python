import email.mime.multipart
import email.mime.text
import smtplib
import mimetypes
import email.message
import email.mime.application


def enviar_email(id_anuncio, nome_anuncio, corretor, menssagem):  
    corpo_email = """
        <H1> Titulo Email</H1>
        Mensagem do email aqui
"""

    msg =  email.mime.multipart.MIMEMultipart()
    msg['Subject'] = 'Teste de email com python'
    msg['From'] = 'bauermann1985@gmail.com'
    msg['To'] = 'bauermann.dev@gmail.com' 

    body = email.mime.text.MIMEText(corpo_email)
    msg.attach(body)

    pdfname = './exemplo.pdf'
    fp = open(pdfname,'rb')
    anexo = email.mime.application.MIMEApplication(fp.read(), __subtipe="pdf")
    fp.close()
    anexo.add_header('Contente-Disposition', 'attachment', filename=pdfname )
    msg.attach(anexo)

    s = smtplib.SMTP('smtp.gmail.com: 587')
    s.starttls()
    s.login('bauermann1985@gmail.com', 'vlxkdgdysrlhdwoz')
    s.sendmail('bauermann1985@gmail.com',['bauermann.dev@gmail.com'], msg.as_string())
    s.quit()



enviar_email()
