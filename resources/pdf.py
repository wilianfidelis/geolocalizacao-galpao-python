from io import BytesIO
from flask_restful import Resource, reqparse, request
from flask_jwt_extended import jwt_required
from models.usuario import UserModel
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import Image, Paragraph, SimpleDocTemplate,  Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.lib.units import inch
import base64
from models.anuncios import AnuncioModel
from models.usuario import UserModel
from models.fotos import FotoModel
from models.quadro_area import QuadroAreasModel
import os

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
    
class CriarPdf(Resource):
    def get(self):
        try:
            pdf = canvas .Canvas('./exemplo.pdf', pagesize=landscape(A4))
            anuncio = AnuncioModel.find_anuncio(1)
            fotodestaque = FotoModel.find_foto_id_destaque(1)
            #dados corretor
            corretor = UserModel.find_user(2)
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
            pdf.drawString(mm_to_p(20), mm_to_p(140), anuncio.titulo)
            pdf.setFont("Helvetica-Bold", 16)
            pdf.setFillColor(colors.HexColor("#000000"))
            pdf.drawString(mm_to_p(20), mm_to_p(132), anuncio.rua + ' - ' + anuncio.bairro)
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
            
            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(158), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(158),"Iluminação: " + anuncio.iluminacao)
            
            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(158), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(158),"Vão entre colunas: " + anuncio.vao_entre_colunas)

            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(158), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(158),"Vaga caminhão: " + anuncio.vagas_caminhao_exclusiva)

            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(158), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(158),"Pé direito: " + anuncio.pe_direito)

            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(153), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(153),"Portas docas: " + str(anuncio.portas_docas))

            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(153), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(153),"Porta paletes: " + anuncio.porta_paletes)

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

            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(128), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(128),"Certificação: " + anuncio.certificacao)

            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(128), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(128),"Sala reunião: " + anuncio.sala_reuniao)

            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(128), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(128),"Patio rotativo: " + anuncio.patio_rotativo)

            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(128), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(128),"Enfermaria: " + anuncio.enfermaria)

            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(123), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(123),"Hoarário funcionamento: " + anuncio.horario_funcionamento)

            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(123), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(123),"Patio fixo: " + anuncio.patio_fixo)

            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(123), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(123),"Casa motorista: " + anuncio.casa_motorista)

            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(123), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(123),"Internet: " + anuncio.internet)

            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(118), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(118),"Restaurante: " + anuncio.restaurante)

            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(118), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(118),"Gerador de energia: " + anuncio.gerador_energia)

            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(118), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(118),"Heliponto: " + anuncio.heliponto)

            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(118), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(118),"Refeitório: " + anuncio.refeitorio)

            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(113), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(113),"Cabine primária: " + anuncio.cabine_primaria)

            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(113), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(113),"Cabine primária: " + anuncio.rota_aviao)

            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(113), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(113),"Auditório: " + anuncio.auditorio)

            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(113), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(113),"Energia: " + anuncio.energia_nemerico)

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

            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(83), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(83),"Portaria 24h: " + anuncio.portaria_24)

            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(83), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(83),"Alarme docas: " + anuncio.alarme_docas)

            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(83), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(83),"Garra de tigre: " + anuncio.garra_tigre)

            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(83), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(83),"Portaria blindada: " + anuncio.portaria_blindada)

            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(78), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(78),"Perimetro monitorado: " + anuncio.perimetro_monitorado)    

            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(78), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(78),"Calusura acesso: " + anuncio.clausura_acesso)

            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(78), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(78),"CFTV: " + anuncio.cfts)

            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(78), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(78),"Pilot segurança: " + anuncio.pilot_seguranca)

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

            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(48), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(48),"Casa bombeiros: " + anuncio.casa_bombeiros)    

            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(48), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(48),"Sprinklers: " + anuncio.sprinklers)

            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(48), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(48),"Químico: " + anuncio.quimicos)

            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(48), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(48),"AVCB: " + anuncio.avcb)

            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(43), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(43),"NFPA: " + anuncio.nfpa)

            pdf.showPage()    

            #BOMBEIRO
            pdf.drawImage(img_regiao, mm_to_p(10), mm_to_p(190), mm_to_p(12), mm_to_p(10))
            pdf.setFillColor(colors.HexColor("#000000"))
            pdf.setFillAlpha(1)
            pdf.setFont("Helvetica-Bold", 20)
            pdf.setFillColor(colors.HexColor("#000000"))
            pdf.drawString(mm_to_p(23), mm_to_p(190), 'Região')   
            pdf.setFont("Helvetica", 10)

            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(180), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(180),"Linhas onibus: " + anuncio.linhas_onibus)

            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(180), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(180),"Base bombeiros: " + anuncio.base_bombeiros + " KM")

            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(180), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(180),"Hospitais: " + anuncio.hospitais + " KM")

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

            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(155), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(155),"Zoneamento: " + anuncio.zoneamento)    

            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(155), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(155),"Laudos ambientais: " + anuncio.laudos_ambientais)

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

            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(130), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(130),"Camara fria: " + anuncio.camara_fria)

            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(130), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(130),"Climatizado: " + anuncio.climatizado)

            pdf.drawImage(img_checked, mm_to_p(150), mm_to_p(130), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(154), mm_to_p(130),"Portico: " + anuncio.portico)

            pdf.drawImage(img_checked, mm_to_p(220), mm_to_p(130), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(224), mm_to_p(130),"Refrigerado: " + anuncio.refrigerado)

            pdf.drawImage(img_checked, mm_to_p(10), mm_to_p(125), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(14), mm_to_p(125),"Ponte rolante: " + anuncio.ponte_rolante)

            pdf.drawImage(img_checked, mm_to_p(80), mm_to_p(125), mm_to_p(3.5), mm_to_p(3.5))
            pdf.drawString(mm_to_p(84), mm_to_p(125),"Balança rodoviária: " + anuncio.balanca_rodoviaria)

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

            pdf.drawString(mm_to_p(10), mm_to_p(45),"Nome: " + corretor.nome)
            pdf.drawString(mm_to_p(10), mm_to_p(38),"CRECI: " + corretor.creci)
            pdf.drawString(mm_to_p(10), mm_to_p(31),"Celular/Whatsapp: " + corretor.celular)
            pdf.drawString(mm_to_p(10), mm_to_p(24),"E-mail: " + corretor.login)


           
            pdf.save()
        except Exception as error:
            print("Erro ao gerar o pdf. Erro: {}".format(error))
        return {"mensagem": "Pdf gerado com sucesso"}

