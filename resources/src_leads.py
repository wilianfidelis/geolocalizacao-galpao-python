from flask_restful import Resource, reqparse
from models.leads import LeadsModel
from flask_jwt_extended import create_access_token, jwt_required
from blacklist import BLACKLIST


atributos = reqparse.RequestParser()
atributos.add_argument('nome', type=str, required=True, help="O campo 'nome' não pode estar em branco")
atributos.add_argument('cnpj', type=str, required=True, help="O campo 'cnpj' não pode estar em branco")
atributos.add_argument('telefone', type=str, required=True, help="O campo 'telefone' não pode estar em branco"  )
atributos.add_argument('email', type=str, required=True, help="O campo 'email' não pode estar em branco")

    
class Leads(Resource):
    # /usuarios/{user_id}  
    @jwt_required()      
    def get(self):
        return {"leads": [lead.json() for lead in  LeadsModel.query.all()]}
    
class LeadsRegister(Resource):
    
    def post(self):
        dados = atributos.parse_args()

        if LeadsModel.find_lead(dados["cnpj"]):
            return {"message": "Lead ja cadastrado"}, 200

        lead = LeadsModel(**dados)
        lead.save_lead()
        return{"message": "Lead cadastrado com sucesso"},201

    