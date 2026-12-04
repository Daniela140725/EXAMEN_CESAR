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

@app.route('/api/tiposContrato')
def tiposContrato():
    tipos = collection.distinct("Tipo de Contrato")
    return jsonify({"TiposContrato": tipos})

@app.route('/api/estadosContrato')
def estadosContrato():
    estados = collection.distinct("Estado Contrato")
    return jsonify({"Estados de Contrato": estados})

@app.route('/api/contratoMayorValor')
def contratoMayorValor():
    contrato = collection.find_one(
        sort=[("Valor del Contrato", -1)]
    )

    if contrato:
        contrato["_id"] = str(contrato["_id"])

    return jsonify({"Contrato Mayor valor": contrato})

@app.route('/api/cantidadContratosTipo')
def cantidadContratosTipo():
    tipos = collection.aggregate([
        {"$group": {
            "_id": "$Tipo de Contrato",
            "cantidad": {"$sum": 1}
        }}
    ])
    resultado = list(tipos)
    return jsonify({"Cantidad por tipo": resultado})

@app.route('/api/contratosEjecucionPopayan')
def contratosEjecucionPopayan():
    contratos = collection.find(
        {"Estado Contrato": "En ejecución", "Ciudad": "Popayán"},
        {"_id": 0, "Proveedor Adjudicado": 1, "Valor del Contrato": 1}
    )
    resultado = list(contratos)
    return jsonify({"Contratistas": resultado})

