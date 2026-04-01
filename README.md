# 🧾 Laboratório de Nota Fiscal — Flask

Sistema de cadastro de nota fiscal para testes de automação web.

---

## Instalação

```bash
pip install flask pandas openpyxl
```

Para usar os exemplos de automação:

```bash
pip install selenium webdriver-manager   # para exemplo_selenium.py
pip install requests                     # para exemplo_requests.py
```

---

## Execução

```bash
python app.py
```

Acesse: **http://localhost:5000**

---

## Rotas disponíveis

| Método | Rota         | Descrição                              |
|--------|--------------|----------------------------------------|
| GET    | `/`          | Formulário de cadastro                 |
| POST   | `/cadastrar` | Recebe JSON e salva em Excel           |
| GET    | `/notas`     | Retorna todas as notas em JSON         |

---

## IDs dos campos (para Selenium)

| ID               | Tipo      | Obrigatório |
|------------------|-----------|-------------|
| `numero_nf`      | text      | ✅          |
| `serie`          | text      | —           |
| `data_emissao`   | date      | —           |
| `cnpj`           | text      | ✅          |
| `razao_social`   | text      | ✅          |
| `valor_total`    | number    | —           |
| `qtd_itens`      | number    | —           |
| `descricao`      | textarea  | —           |
| `tipo_pagamento` | select    | —           |
| `btn-cadastrar`  | button    | —           |
| `btn-limpar`     | button    | —           |
| `msg`            | div       | — (feedback)|

---

## Payload JSON (POST /cadastrar)

```json
{
  "numero_nf":      "000123",
  "serie":          "001",
  "data_emissao":   "2025-08-15",
  "cnpj":           "12.345.678/0001-99",
  "razao_social":   "Empresa Exemplo Ltda.",
  "valor_total":    "1500.00",
  "qtd_itens":      "3",
  "descricao":      "Notebook, Mouse e Teclado",
  "tipo_pagamento": "PIX"
}
```

---

## Exemplos de automação incluídos

- **`exemplo_selenium.py`** — preenche o formulário via browser
- **`exemplo_requests.py`** — testa a API diretamente (sem browser)

---

## Dados salvos

Arquivo: `notas_fiscais.xlsx`

Colunas: Numero NF · Serie · Data Emissao · CNPJ Emitente · Razao Social · Valor Total · Descricao Produtos · Qtd Itens · Tipo Pagamento · Data Cadastro
