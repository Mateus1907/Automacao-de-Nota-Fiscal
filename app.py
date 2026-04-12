from flask import Flask, request, jsonify, render_template
import pandas as pd
from datetime import datetime
import os

app = Flask(__name__)

EXCEL_FILE = "notas_fiscais.xlsx"

def get_or_create_excel():
    columns = [
        "Numero NF", "Serie", "Data Emissao", "CNPJ Emitente",
        "Razao Social", "Valor Total", "Descricao Produtos",
        "Qtd Itens", "Tipo Pagamento", "Data Cadastro"
    ]
    if not os.path.exists(EXCEL_FILE):
        pd.DataFrame(columns=columns).to_excel(EXCEL_FILE, index=False)
    return pd.read_excel(EXCEL_FILE)

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    data = request.get_json() or request.form.to_dict()

    numero_nf      = str(data.get("numero_nf", "")).strip()
    serie          = str(data.get("serie", "")).strip()
    data_emissao   = str(data.get("data_emissao", "")).strip()
    cnpj           = str(data.get("cnpj", "")).strip()
    razao_social   = str(data.get("razao_social", "")).strip()
    valor_total    = str(data.get("valor_total", "")).strip()
    descricao      = str(data.get("descricao", "")).strip()
    qtd_itens      = str(data.get("qtd_itens", "")).strip()
    tipo_pagamento = str(data.get("tipo_pagamento", "")).strip()

    if not numero_nf or not cnpj or not razao_social:
        return jsonify({
            "success": False,
            "message": "Campos obrigatorios nao preenchidos: Numero NF, CNPJ e Razao Social."
        }), 400

    df = get_or_create_excel()

    nova = {
        "Numero NF":          numero_nf,
        "Serie":              serie,
        "Data Emissao":       data_emissao,
        "CNPJ Emitente":      cnpj,
        "Razao Social":       razao_social,
        "Valor Total":        valor_total,
        "Descricao Produtos": descricao,
        "Qtd Itens":          qtd_itens,
        "Tipo Pagamento":     tipo_pagamento,
        "Data Cadastro":      datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    }

    df = pd.concat([df, pd.DataFrame([nova])], ignore_index=True)
    df.to_excel(EXCEL_FILE, index=False)

    return jsonify({
        "success": True,
        "message": f"Nota Fiscal {numero_nf} cadastrada com sucesso!"
    })

@app.route("/notas", methods=["GET"])
def listar():
    """Endpoint auxiliar — retorna todas as notas em JSON (util para testes)."""
    df = get_or_create_excel()
    return jsonify(df.to_dict(orient="records"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
