"""
Exemplo de automacao via requests (sem navegador)
Instale: pip install requests
Execute o app Flask antes: python app.py
"""

import requests

BASE_URL = "http://localhost:5000"


def cadastrar_nota(payload: dict) -> dict:
    res = requests.post(f"{BASE_URL}/cadastrar", json=payload)
    res.raise_for_status()
    return res.json()


def listar_notas() -> list:
    res = requests.get(f"{BASE_URL}/notas")
    res.raise_for_status()
    return res.json()


# ── Casos de teste ──────────────────────────────────────────────────────────

def test_cadastro_valido():
    payload = {
        "numero_nf":      "000100",
        "serie":          "001",
        "data_emissao":   "2025-08-01",
        "cnpj":           "11.222.333/0001-44",
        "razao_social":   "Fornecedora Alpha Ltda.",
        "valor_total":    "2500.50",
        "qtd_itens":      "5",
        "descricao":      "Produtos de informatica variados",
        "tipo_pagamento": "Cartao"
    }
    data = cadastrar_nota(payload)
    assert data["success"] is True, f"Esperava success=True, got: {data}"
    print(f"[OK] test_cadastro_valido — {data['message']}")


def test_campos_obrigatorios():
    """Deve falhar sem numero_nf, cnpj e razao_social."""
    payload = {
        "numero_nf":    "",    # obrigatorio ausente
        "cnpj":         "",    # obrigatorio ausente
        "razao_social": ""     # obrigatorio ausente
    }
    res = requests.post(f"{BASE_URL}/cadastrar", json=payload)
    data = res.json()
    assert res.status_code == 400
    assert data["success"] is False
    print(f"[OK] test_campos_obrigatorios — backend rejeitou corretamente: {data['message']}")


def test_multiplos_cadastros():
    notas = [
        {"numero_nf": "000201", "cnpj": "22.333.444/0001-55",
         "razao_social": "Beta Comercio ME", "tipo_pagamento": "PIX",
         "valor_total": "320.00", "qtd_itens": "2", "serie": "001",
         "data_emissao": "2025-08-10", "descricao": "Canetas e cadernos"},
        {"numero_nf": "000202", "cnpj": "33.444.555/0001-66",
         "razao_social": "Gamma Servicos Eireli", "tipo_pagamento": "Boleto",
         "valor_total": "8750.00", "qtd_itens": "10", "serie": "002",
         "data_emissao": "2025-08-11", "descricao": "Consultoria mensal"},
    ]
    for nota in notas:
        data = cadastrar_nota(nota)
        assert data["success"] is True
        print(f"[OK] test_multiplos_cadastros — NF {nota['numero_nf']} cadastrada")


def test_listar_notas():
    notas = listar_notas()
    assert isinstance(notas, list)
    print(f"[OK] test_listar_notas — {len(notas)} nota(s) no sistema")
    if notas:
        print(f"     Ultima nota: NF {notas[-1].get('Numero NF')} — {notas[-1].get('Razao Social')}")


if __name__ == "__main__":
    print("=== Testes via requests ===\n")
    test_cadastro_valido()
    test_campos_obrigatorios()
    test_multiplos_cadastros()
    test_listar_notas()
    print("\n✅ Todos os testes concluidos!")
