from flask_restful import Resource, reqparse
from models.hotel import HotelModel
from flask_jwt_extended import jwt_required

class Hoteis(Resource):
    def get(self):
        
        """
        path_params = reqparse.RequestParser()
        path_params.add_argument('cidade', type=str)
        path_params.add_argument('estrelas_min', type=float)
        path_params.add_argument('estrelas_max', type=float)
        path_params.add_argument('diaria_min', type=float)
        path_params.add_argument('diaria_max', type=float)
        path_params.add_argument('limit', type=int)
        path_params.add_argument('offset', type=int)


        connection = sqlite3.connect(user='postgres', password='postgres', host='localhost', port=5432, database='kotar')
        cursor = connection.cursor()
        #dados = path_params.parse_args()
        
        #dicionario comprehencion
        
        dados_validos = {chave:dados[chave] for chave in dados if dados[chave] is not None}
        parametros = normalize_path_params(**dados_validos)
        
        if not parametros.get('cidade'):
            consulta = "SELECT * FROM hoteis \
            WHERE (estrelas > %s and estrelas < %s) and \
            (diaria > %s and diaria < %s )\
            LIMIT %s OFFSET %s"
            tupla = tuple([parametros[chave] for chave in parametros])
            resultado = cursor.execute(consulta, tupla)
        else: 
            consulta = "SELECT * FROM hoteis \
            WHERE (estrelas > %s and estrelas < %s) and \
            (diaria > %s and diaria < %s )\
            AND cidade = %s LIMIT %s OFFSET %s"
            tupla = tuple([parametros[chave] for chave in parametros])
            resultado = cursor.execute(consulta, tupla)
        
        
        consulta = "select * from hoteis"
        cursor.execute(consulta)
        resultado = cursor.fectchall()
        hoteis = []
        for linha in resultado:
            hoteis.append({
            "hotel_id": linha[0],
            "nome": linha[1],
            "estrelas": linha[2],
            "diaria": linha[3],
            "cidade": linha[4]
            })        
        return {"hoteis": hoteis}
        """
class Hotel(Resource):
    argument = reqparse.RequestParser()
    argument.add_argument('nome', type=str, required=True, help="The field nome de not be left blanck")
    argument.add_argument('estrelas')
    argument.add_argument('diaria', type=float, required=True, help="The field diaria is nos as blanck")
    argument.add_argument('cidade')
        
    def get(self, id):
        hotel = HotelModel.find_hotel(id)
        if hotel:
            return hotel.json()
        return {'message': 'Hotel not found'}, 404

    @jwt_required()
    def post(self, id):
        if HotelModel.find_hotel(id):
            return {"message":"Hotel id '{}' already exists".format(id)},400
        dados = Hotel.argument.parse_args()
        hotel = HotelModel(id, **dados)
        try:
            hotel.save_hotel()
        except:
            return {"message": "An internal error ocurred trying to save hotel"},500
        return hotel.json(),201
    @jwt_required()
    def put(self, id):
        dados = Hotel.argument.parse_args()
        #novo_hotel = {'hotel_id': id, **dados}
        hotel_encontrado = HotelModel.find_hotel(id)        
        if hotel_encontrado: 
            hotel_encontrado.update_hotel(**dados)
            hotel_encontrado.save_hotel()
            return hotel_encontrado.json(), 200        
        hotel = HotelModel(id, **dados)
        try:
            hotel.save_hotel()
        except:
            return {"message": "An internal error ocurred trying to save hotel"},500
        return hotel.json(),201

    @jwt_required()
    def delete(self,id):
        hotel = HotelModel.find_hotel(id)
        if hotel:
            try:
              hotel.delete_hotel()
            except:
                return {"message": "não foi possivel deletar o hotel"}, 500
            return {'message': 'Hotel deleted.' }
        return {"message":"Hotel not found."}, 404