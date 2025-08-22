from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
import smtplib
import mimetypes
import email.message
import email.mime.application
from flask_restful import Resource, reqparse, request
from flask_jwt_extended import jwt_required
from models.usuario import UserModel
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import Image, Paragraph, SimpleDocTemplate,  Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.utils import ImageReader
import base64
from models.anuncios import AnuncioModel
from models.usuario import UserModel
from models.fotos import FotoModel
from models.quadro_area import QuadroAreasModel
import os

atributos = reqparse.RequestParser()
atributos.add_argument('id_anuncio', type=int)
atributos.add_argument('nome_anuncio', type=str)
atributos.add_argument('mensagem', type=str)
atributos.add_argument('destinatario', type=str)
atributos.add_argument('corretor', type=int)

path_img_folha_rosto = './assets/folha_rosto.jpg'
logo = './assets/logo.jpg'
img_galpao = './assets/galpao.jpg'
img_estrutura = './assets/estrutura.jpg'
img_seguranca = './assets/seguranca.jpg'
img_bombeiro = './assets/bombeiro.jpg'
img_regiao = './assets/regiao.jpg'
img_prefeitura = './assets/prefeitura.jpg'
img_opcionais = './assets/opcionais.jpg'
img_checked = './assets/checked.jpg'

def mm_to_p(mm):
    return mm/0.352777

def quebrar_string(texto, largura_maxima, p):
    palavras = texto.split()
    linhas = []
    linha_atual = ""
    for palavra in palavras:
        if p.stringWidth(linha_atual + " " + palavra) < largura_maxima:
            linha_atual += " " + palavra if linha_atual else palavra
        else:
            linhas.append(linha_atual)
            linha_atual = palavra
    linhas.append(linha_atual)
    return linhas

def ValidaLocado(locado):
    if locado == True :
        return "Locado"
    else:
        return "Livre"
    
def obter_dados_do_banco(id_anuncio):
    quadro = QuadroAreasModel.query.filter_by(id_anuncio=id_anuncio).all()
    data = []
    if quadro:
        for q in quadro :
            data.append({"Modulo":q.modulo, 
                         "Capac. Piso":str(q.piso_industrial), 
                         "Recepção":str(q.recepcao), 
                         "Docas":str(q.docas), 
                         "Abl Total":str(q.abl_total), 
                         "Marquise":str(q.marquise), 
                         "Mesanino":str(q.mesanino), 
                         "Vagas Auto":str(q.vagas_auto), 
                         "Locado":ValidaLocado(q.locado)})    
    return data  

class EnviaPDFAnuncio(Resource):
    @jwt_required()
    def post(self):
        try:
            dados = atributos.parse_args()

            corretor =  UserModel.query.filter_by(id=dados['corretor']).first()
            nome_corretor = corretor.nome
            telefone = corretor.telefone
            anuncio = dados['id_anuncio']
            nome_anuncio = dados['nome_anuncio']
            mensagem = dados['mensagem']
            id_anuncio = dados['id_anuncio']
            id_corretor = dados['corretor']
            corpo_email = f"""<html>
            <head>
            </head>
            <body style="display: flex; justify-content: center;">
                <div style="width: 20cm;">
                <form style="background: #f9f9f9; padding: 20px; border-radius: 5px;">
                <br>
                <h1 style="text-align: center; color: rgb(49, 49, 207);"><strong>{nome_anuncio}</strong></h1>
                <br>
                <p style="font-size: large;">{mensagem}</p>
                <br>
                <p style="font-size: large;"><Strong>Corretor:</Strong> {nome_corretor}</p>
                <p style="font-size: large;"><Strong>Telefone: </Strong>{telefone}</p>
                </form>
                </div>
            </body>
            </html>
            """

            msg =  MIMEMultipart()
            msg['Subject'] = f'Anuncio {anuncio}'
            msg['From'] = 'desenvolvedorkotar@gmail.com'
            msg['To'] = dados['destinatario'] 

            body = MIMEText(corpo_email, 'html')
            msg.attach(body)


            pdfname = "anuncio.pdf"
            cria_pdf(nome_arquivo=pdfname,id_corretor=id_corretor,id_anuncio=id_anuncio)
            with open("anuncio.pdf",'rb') as fp:
                anexo = MIMEApplication(fp.read(), _subtipe="pdf")
                anexo.add_header('Content-Disposition', 'attachment', filename="anuncio.pdf" )
                msg.attach(anexo)

            s = smtplib.SMTP('smtp.gmail.com: 587')
            s.starttls()
            s.login('desenvolvedorkotar@gmail.com', 'xrbvscitourndbju')
            s.sendmail('desenvolvedorkotar@gmail.com',[dados['destinatario']], msg.as_string())
            s.quit()

            fp.close()
            if os.path.exists(pdfname):
                os.remove(pdfname)
        except Exception as e : 
            return{"message": "Não foi possivel enviar o e-mail. Erro {}".format(e)}, 500
        return {"mensagem": "E-mail enviado com suscesso."}

#função que constroi o pdf 
def cria_pdf(nome_arquivo, id_corretor, id_anuncio):
    try:
        pdf = canvas .Canvas(nome_arquivo, pagesize=landscape(A4))
        anuncio = AnuncioModel.find_anuncio(id_anuncio)
        fotodestaque = FotoModel.find_foto_id_destaque(id_anuncio)
        #dados corretor
        corretor = UserModel.find_user(id_corretor)
        if corretor:
             nome_corretor = corretor.nome
             telefone = corretor.celular
             email = corretor.login
        
        #IMAGEM FOLHA ROSTO
        pdf.setFillAlpha(0.3)
        pdf.drawImage(path_img_folha_rosto, mm_to_p(0), mm_to_p(0), mm_to_p(297), mm_to_p(210))                        
        #LOGO FOLHA ROSTO    
        pdf.setFillAlpha(1)        
        pdf.drawImage(logo, mm_to_p(20), mm_to_p(150), mm_to_p(120) )   
        #TITULO FOLHA ROSTO
        pdf.setFont("Helvetica-Bold", 22)
        pdf.setFillColor(colors.HexColor("#000000"))
        if anuncio.titulo is not None:
            pdf.drawString(mm_to_p(20), mm_to_p(140), anuncio.titulo)
        pdf.setFont("Helvetica-Bold", 16)
        pdf.setFillColor(colors.HexColor("#000000"))
        if anuncio.rua is not None and anuncio.bairro is not None:
            pdf.drawString(mm_to_p(20), mm_to_p(132), anuncio.rua + ' - ' + anuncio.bairro)
        if anuncio.cidade is not None and anuncio.estado is not None and anuncio.cep is not None:
            pdf.drawString(mm_to_p(20), mm_to_p(125), anuncio.cidade + '/' + anuncio.estado + ' - ' + anuncio.cep)
        #RODAPE FOLHA ROSTO - DADOS KOTAR
        pdf.setFont("Helvetica-Bold", 10)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(80), mm_to_p(25), 'Kotar Empreendimentos Imobiliarios - Telefone: 11 9 4746 - 8216')
        pdf.drawString(mm_to_p(90), mm_to_p(20), 'Site: www.kotar.com.br - E-mail: contato@kotar.com.br')
        
        #SEGUNDA PAGINA
        pdf.showPage()
        pdf.setFillColor(colors.HexColor("#00bbe5"))
        pdf.setFillAlpha(1)
        pdf.setFont("Helvetica-Bold", 32)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(10), mm_to_p(190), 'Quadro de Áreas')   
        pdf.setFillColor(colors.HexColor("#00bbe5"))
        pdf.setFillAlpha(1)
        pdf.rect(mm_to_p(10), mm_to_p(185), mm_to_p(50), mm_to_p(3), fill=1, stroke=False)    
        
        #CRIA TABELA COM O QUADRO DE ÁREAS
        dados = obter_dados_do_banco(7)
        tabela_dados = []
        cabecalhos = list(dados[0].keys())
        tabela_dados.append(cabecalhos)
        for linha in dados:
            tabela_dados.append([str(valor) for valor in linha.values()])
        largura_colunas = [mm_to_p(60), mm_to_p(25), mm_to_p(25), mm_to_p(25), mm_to_p(25), mm_to_p(25), mm_to_p(25), mm_to_p(25), mm_to_p(25)]
        # Criando a tabela
        tabela = Table(tabela_dados, largura_colunas)
        # Estilo da tabela
        estilo_tabela = [
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor("#00bbe5")),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor("#D3D3D3"))
        ]
        indice_coluna_locado = cabecalhos.index("Locado")
        for i in range(1, len(tabela_dados)):  # Começa do índice 1 para ignorar o cabeçalho
            if tabela_dados[i][indice_coluna_locado] == "Locado":
                estilo_tabela.append(('TEXTCOLOR', (0, i), (-1, i), colors.red))
        tabela.setStyle(estilo_tabela)
        # Posicionando a tabela no canvas
        largura, altura = landscape(A4)
        largura_tabela, altura_tabela = tabela.wrapOn(pdf, largura, altura)
        tabela.drawOn(pdf, mm_to_p(15), mm_to_p( altura - altura_tabela - 110))    
        
        #TERCEIRA PAGINA
        pdf.showPage()
                 
        pdf.setFillColor(colors.HexColor("#00bbe5"))
        pdf.setFillAlpha(1)
        pdf.setFont("Helvetica-Bold", 32)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(10), mm_to_p(190), 'Visão Geral')   
        pdf.setFillColor(colors.HexColor("#00bbe5"))
        pdf.setFillAlpha(1)
        pdf.rect(mm_to_p(10), mm_to_p(185), mm_to_p(50), mm_to_p(3), fill=1, stroke=False)    
        pdf.setFillColor(colors.HexColor("#00bbe5"))
        pdf.setFillAlpha(1)
        pdf.setFont("Helvetica", 12)
        pdf.setFillColor(colors.HexColor("#000000"))
        linhas = quebrar_string(anuncio.descricao, mm_to_p(280), pdf)
        altura = 180
        for linha in linhas:
            pdf.drawString(mm_to_p(10), mm_to_p(altura), linha)
            altura -= mm_to_p(2)
        #FOTO DESTAQUE
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.setFillAlpha(1)
        pdf.setFont("Helvetica", 10)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(15), mm_to_p(6), '*Foto Fachada')   
        
        if fotodestaque:
            foto = base64.b64decode(fotodestaque.foto)
            with open('img.jpeg', "wb") as img:
                img.write(foto)
            pdf.drawImage('img.jpeg', mm_to_p(15), mm_to_p(10), mm_to_p(260), mm_to_p(altura - 15) )
            if os.path.exists('img.jpeg'):
                 os.remove('img.jpeg')
        
        #QUARTA PAGINA
        pdf.showPage()
        pdf.setFillColor(colors.HexColor("#00bbe5"))
        pdf.setFillAlpha(1)
        pdf.setFont("Helvetica-Bold", 32)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(10), mm_to_p(190), 'Características')   
        pdf.setFillColor(colors.HexColor("#00bbe5"))
        pdf.setFillAlpha(1)
        pdf.rect(mm_to_p(10), mm_to_p(185), mm_to_p(50), mm_to_p(3), fill=1, stroke=False)    
        pdf.setFont("Helvetica", 11)
        pdf.setFillColor(colors.HexColor("#000000"))
        #GALPÃO
        pdf.drawImage(img_galpao, mm_to_p(10), mm_to_p(168), mm_to_p(12), mm_to_p(10))
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.setFillAlpha(1)
        pdf.setFont("Helvetica-Bold", 20)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(23), mm_to_p(168), 'Galpão')   
        pdf.setFont("Helvetica", 10)
        
        if anuncio.iluminacao is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(158), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(158),"Iluminação: " + anuncio.iluminacao)
        
        if anuncio.vao_entre_colunas is not None:
            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(158), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(158),"Vão entre colunas: " + anuncio.vao_entre_colunas)

        if anuncio.vagas_caminhao_exclusiva is not None:
            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(158), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(158),"Vaga caminhão: " + anuncio.vagas_caminhao_exclusiva)

        if anuncio.pe_direito is not None:
            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(158), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(158),"Pé direito: " + anuncio.pe_direito)

        if anuncio.portas_docas is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(153), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(153),"Portas docas: " + str(anuncio.portas_docas))

        if anuncio.porta_paletes is not None:
            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(153), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(153),"Porta paletes: " + anuncio.porta_paletes)

        if anuncio.capacidade_piso is not None:
            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(153), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(153),"Capacidade do piso: " + str(anuncio.capacidade_piso))
        
        #ESTRUTURA
        pdf.drawImage(img_estrutura, mm_to_p(10), mm_to_p(138), mm_to_p(12), mm_to_p(10))
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.setFillAlpha(1)
        pdf.setFont("Helvetica-Bold", 20)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(23), mm_to_p(138), 'Estrutura do condomínio')   
        pdf.setFont("Helvetica", 10)

        if anuncio.certificacao is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(128), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(128),"Certificação: " + anuncio.certificacao)

        if anuncio.sala_reuniao is not None:
            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(128), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(128),"Sala reunião: " + anuncio.sala_reuniao)
        
        if anuncio.patio_rotativo is not None:
            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(128), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(128),"Patio rotativo: " + anuncio.patio_rotativo)

        if anuncio.enfermaria is not None: 
            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(128), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(128),"Enfermaria: " + anuncio.enfermaria)

        if anuncio.horario_funcionamento is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(123), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(123),"Hoarário funcionamento: " + anuncio.horario_funcionamento)

        if anuncio.patio_fixo is not None:
            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(123), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(123),"Patio fixo: " + anuncio.patio_fixo)

        if anuncio.casa_motorista is not None:
            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(123), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(123),"Casa motorista: " + anuncio.casa_motorista)

        if anuncio.internet is not None:
            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(123), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(123),"Internet: " + anuncio.internet)

        if anuncio.restaurante is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(118), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(118),"Restaurante: " + anuncio.restaurante)

        if anuncio.gerador_energia is not None:
            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(118), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(118),"Gerador de energia: " + anuncio.gerador_energia)

        if anuncio.heliponto is not None:
            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(118), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(118),"Heliponto: " + anuncio.heliponto)

        if anuncio.refeitorio is not None:
            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(118), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(118),"Refeitório: " + anuncio.refeitorio)

        if anuncio.cabine_primaria is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(113), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(113),"Cabine primária: " + anuncio.cabine_primaria)

        if anuncio.rota_aviao is not None:
            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(113), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(113),"Cabine primária: " + anuncio.rota_aviao)

        if anuncio.auditorio is not None:
            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(113), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(113),"Auditório: " + anuncio.auditorio)

        if anuncio.energia_nemerico is not None:
            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(113), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(113),"Energia: " + anuncio.energia_nemerico)

        if anuncio.agua_chuca is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(108), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(108),"Captação agua da chuva: " + anuncio.agua_chuca)
        
        #SEGURANÇA
        pdf.drawImage(img_seguranca, mm_to_p(10), mm_to_p(93), mm_to_p(12), mm_to_p(10))
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.setFillAlpha(1)
        pdf.setFont("Helvetica-Bold", 20)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(23), mm_to_p(93), 'Segurança')   
        pdf.setFont("Helvetica", 10)

        if anuncio.portaria_24 is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(83), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(83),"Portaria 24h: " + anuncio.portaria_24)
        
        if anuncio.alarme_docas is not None:
            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(83), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(83),"Alarme docas: " + anuncio.alarme_docas)

        if anuncio.garra_tigre is not None:
            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(83), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(83),"Garra de tigre: " + anuncio.garra_tigre)

        if anuncio.portaria_blindada is not None:
            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(83), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(83),"Portaria blindada: " + anuncio.portaria_blindada)

        if anuncio.perimetro_monitorado is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(78), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(78),"Perimetro monitorado: " + anuncio.perimetro_monitorado)    

        if anuncio.clausura_acesso is not None:
            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(78), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(78),"Calusura acesso: " + anuncio.clausura_acesso)

        if anuncio.cfts is not None:
            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(78), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(78),"CFTV: " + anuncio.cfts)

        if anuncio.pilot_seguranca is not None:
            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(78), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(78),"Pilot segurança: " + anuncio.pilot_seguranca)

        if anuncio.seguranca_armada is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(73), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(73),"Segurança armada: " + anuncio.seguranca_armada)
        
        #BOMBEIRO
        pdf.drawImage(img_bombeiro, mm_to_p(10), mm_to_p(58), mm_to_p(12), mm_to_p(10))
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.setFillAlpha(1)
        pdf.setFont("Helvetica-Bold", 20)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(23), mm_to_p(58), 'Bombeiro')   
        pdf.setFont("Helvetica", 10)
        
        if anuncio.casa_bombeiros is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(48), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(48),"Casa bombeiros: " + anuncio.casa_bombeiros)
        
        if anuncio.sprinklers is not None:    
            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(48), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(48),"Sprinklers: " + anuncio.sprinklers)
        
        if anuncio.quimicos is not None:
            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(48), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(48),"Químico: " + anuncio.quimicos)

        if anuncio.avcb is not None:
            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(48), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(48),"AVCB: " + anuncio.avcb)

        if anuncio.nfpa is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(43), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(43),"NFPA: " + anuncio.nfpa)
        pdf.showPage()  
 
        #REGIÃO
        pdf.drawImage(img_regiao, mm_to_p(10), mm_to_p(190), mm_to_p(12), mm_to_p(10))
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.setFillAlpha(1)
        pdf.setFont("Helvetica-Bold", 20)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(23), mm_to_p(190), 'Região')   
        pdf.setFont("Helvetica", 10)

        if anuncio.linhas_onibus is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(180), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(180),"Linhas onibus: " + anuncio.linhas_onibus)

        if anuncio.base_bombeiros is not None:
            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(180), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(180),"Base bombeiros: " + anuncio.base_bombeiros + " KM")

        if anuncio.hospitais is not None:
            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(180), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(180),"Hospitais: " + anuncio.hospitais + " KM")

        if anuncio.base_policia is not None:
            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(180), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(180),"Base policia: " + anuncio.base_policia + " KM")
        #PREFEITURA/AMBIENTAL
        pdf.drawImage(img_prefeitura, mm_to_p(10), mm_to_p(165), mm_to_p(12), mm_to_p(10))
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.setFillAlpha(1)
        pdf.setFont("Helvetica-Bold", 20)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(23), mm_to_p(165), 'Prefeitura/Ambiental')   
        pdf.setFont("Helvetica", 10)

        if anuncio.zoneamento is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(155), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(155),"Zoneamento: " + anuncio.zoneamento)    
        
        if anuncio.laudos_ambientais is not None:
            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(155), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(155),"Laudos ambientais: " + anuncio.laudos_ambientais)

        if anuncio.anvisa is not None: 
            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(155), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(155),"ANVISA: " + anuncio.anvisa)
        #OPCIONAIS
        pdf.drawImage(img_opcionais, mm_to_p(10), mm_to_p(140), mm_to_p(12), mm_to_p(10))
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.setFillAlpha(1)
        pdf.setFont("Helvetica-Bold", 20)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(23), mm_to_p(140), 'Opcionais')   
        pdf.setFont("Helvetica", 10)
        if anuncio.camara_fria is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(130), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(130),"Camara fria: " + anuncio.camara_fria)

        if anuncio.climatizado is not None:
            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(130), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(130),"Climatizado: " + anuncio.climatizado)

        if anuncio.portico is not None:
            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(130), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(130),"Portico: " + anuncio.portico)

        if anuncio.refrigerado is not None:
            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(130), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(130),"Refrigerado: " + anuncio.refrigerado)

        if anuncio.ponte_rolante is not None:
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(125), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(125),"Ponte rolante: " + anuncio.ponte_rolante)

        if anuncio.balanca_rodoviaria is not None:
            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(125), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(125),"Balança rodoviária: " + anuncio.balanca_rodoviaria)
        
        if anuncio.gerador_modulo is not None:
            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(125), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(125),"Gerador módulo: " + anuncio.gerador_modulo)

        pdf.setFillColor(colors.HexColor("#00bbe5"))
        pdf.setFillAlpha(1)
        pdf.setFont("Helvetica-Bold", 32)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(10), mm_to_p(110), 'Investimento Mensal')   
        pdf.setFillColor(colors.HexColor("#00bbe5"))
        pdf.setFillAlpha(1)
        pdf.rect(mm_to_p(10), mm_to_p(105), mm_to_p(50), mm_to_p(3), fill=1, stroke=False)    
        pdf.setFont("Helvetica", 16)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(15), mm_to_p(95),"Valor de investimento mensal por m² em: Aluguel: R$ {:.2f}, IPTU: R$ {:.2f}, Condomínio: R$ {:.2f}".format(anuncio.valor_aluguel_m, anuncio.valor_iptu_m, anuncio.valor_condominio_m))
        pdf.drawString(mm_to_p(25), mm_to_p(87),"Converse com nosso corretor e verifique as melhores opções para seu empreendimento,")
        pdf.drawString(mm_to_p(90), mm_to_p(79),"com certeza temos as melhores opções para você.")
        pdf.setFillColor(colors.HexColor("#00bbe5"))
        pdf.setFillAlpha(1)
        pdf.setFont("Helvetica-Bold", 32)
        pdf.setFillColor(colors.HexColor("#000000"))
        pdf.drawString(mm_to_p(10), mm_to_p(64), 'Corretor')   
        pdf.setFillColor(colors.HexColor("#00bbe5"))
        pdf.setFillAlpha(1)
        pdf.rect(mm_to_p(10), mm_to_p(59), mm_to_p(50), mm_to_p(3), fill=1, stroke=False)    
        pdf.setFont("Helvetica", 18)
        pdf.setFillColor(colors.HexColor("#000000"))
        if corretor.nome is not None:
            pdf.drawString(mm_to_p(10), mm_to_p(45),"Nome: " + corretor.nome)
        if corretor.creci is not None:
            pdf.drawString(mm_to_p(10), mm_to_p(38),"CRECI: " + corretor.creci)
        if corretor.celular is not None:
            pdf.drawString(mm_to_p(10), mm_to_p(31),"Celular/Whatsapp: " + corretor.celular)
        if corretor.login is not None:
            pdf.drawString(mm_to_p(10), mm_to_p(24),"E-mail: " + corretor.login)
        
        pdf.save()
    except Exception as error:
        print("Erro ao gerar o pdf. Erro: {}".format(error))
    return {"mensagem": "Pdf gerado com sucesso"}