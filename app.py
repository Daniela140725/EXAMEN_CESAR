from flask import Flask
from pymongo import MongoClient
from dotenv import load_dotenv
from flask import jsonify
import os

load_dotenv()
app=Flask(__name__)
# Configuración de la conexión a MongoDB
mongo_uri = os.getenv("MONGO_URI")
client = MongoClient(mongo_uri)
db = client["CONTRATOS_SENA_DANIELA"]
collection = db["CONTRATOS_MURCIA"]

@app.route('/api/cantidadContratos')
def cantidadContratos():
    cantidad = collection.count_documents({"Ciudad": "Popayán"})
    return jsonify({"CantidadContratos": cantidad})
@app.route('/api/cantidadContratosCiudad/<ciudad>')

def cantidadContratosCiudad(ciudad):
    cantidad = collection.count_documents({"Ciudad": ciudad})
    return jsonify({"Ciudad": ciudad, "CantidadContratos": cantidad})