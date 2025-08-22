from flask import send_from_directory
from flask_restful import Resource, reqparse, request
from models.planta import PlantaModel
from flask_jwt_extended import jwt_required
import os

##atributos = reqparse.RequestParser()
##atributos.add_argument('id_anuncio', type=int, required=True, help="O campo 'id_anuncio' deve ser preenchido")
##atributos.add_argument('arquivo', type=str, required=True, help="O campo 'arquivo' deve ser preenchido")

diretorio = '/run/media/bauermanndev/Novo volume/Estudos/Python/Udemy/RestApiFlask/Rest_Crud_Memoria/plantas'

class ArquivoDelete(Resource):
    #delete
    @jwt_required()
    def delete(self,id):
        planta = PlantaModel.find_foto_id(id)
        if planta:
            try:
              planta.delete_foto()
            except:
                return {"message": "Não foi possivel deletar o arquivo selecionado"}, 500
            return {'message': 'Arquivo deletado.' }, 200
        return {"message":"Arquivo não encontrado."}, 404

class ArquivoRegistro(Resource):
    #post
    @jwt_required()
    def post(self):
        try:
            print(request.files.get('arquivo'))
            arquivo = request.files.get('arquivo')
            print(arquivo)
            nome_arquivo = arquivo.filename
            arquivo.save(os.path.join(diretorio, nome_arquivo))
            caminho_arquivo = os.path.join(diretorio, nome_arquivo)
            id_anuncio = request.form['id_anuncio']
            new_file = PlantaModel(id_anuncio=id_anuncio,arquivo=caminho_arquivo) 
            PlantaModel.save_arrquivo(new_file)       
        except Exception as error:
            return {"Erro": "Erro ao salvar arquivo. Erro: {}".format(error)},500
        
        return {"sucesso": "Arquivo salvo com sucesso"}, 201

    
    


