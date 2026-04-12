"""
Exemplo de automação com Selenium WebDriver
Instale: pip install selenium webdriver-manager
Execute o app Flask antes: python app.py
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

BASE_URL = "https://automacao-nota-fiscal.onrender.com/"

def preencher_nota(driver, dados: dict):
    driver.get(BASE_URL)

    wait = WebDriverWait(driver, 10)
    wait.until(EC.presence_of_element_located((By.ID, "numero_nf")))

    driver.find_element(By.ID, "numero_nf").clear()
    driver.find_element(By.ID, "numero_nf").send_keys(dados["numero_nf"])

    driver.find_element(By.ID, "serie").send_keys(dados.get("serie", ""))
    driver.find_element(By.ID, "data_emissao").send_keys(dados.get("data_emissao", ""))
    driver.find_element(By.ID, "cnpj").send_keys(dados.get("cnpj", ""))
    driver.find_element(By.ID, "razao_social").send_keys(dados.get("razao_social", ""))
    driver.find_element(By.ID, "valor_total").send_keys(str(dados.get("valor_total", "")))
    driver.find_element(By.ID, "qtd_itens").send_keys(str(dados.get("qtd_itens", "")))
    driver.find_element(By.ID, "descricao").send_keys(dados.get("descricao", ""))

    select = Select(driver.find_element(By.ID, "tipo_pagamento"))
    select.select_by_visible_text(dados.get("tipo_pagamento", "PIX"))

    driver.find_element(By.ID, "btn-cadastrar").click()

    # Aguarda mensagem de feedback
    msg = wait.until(EC.visibility_of_element_located((By.ID, "msg")))
    print(f"[Selenium] Resposta: {msg.text}")
    return msg.text


def testar_limpar(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "numero_nf").send_keys("TEST999")
    driver.find_element(By.ID, "btn-limpar").click()
    valor = driver.find_element(By.ID, "numero_nf").get_attribute("value")
    assert valor == "", f"Campo nao foi limpo! Valor atual: {valor}"
    print("[Selenium] Botão Limpar OK — campos zerados.")


while True:
    if __name__ == "__main__":
        options = Options()
        options.add_argument('--headless')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        # options.add_argument("--headless")   # Descomente para rodar sem janela

        driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),
            options=options
        )
        driver.maximize_window()

        try:
            nota = {
                "numero_nf":      "000456",
                "serie":          "001",
                "data_emissao":   "2025-08-15",
                "cnpj":           "12.345.678/0001-99",
                "razao_social":   "Empresa Teste Ltda.",
                "valor_total":    "1500.00",
                "qtd_itens":      "3",
                "descricao":      "Notebook, Mouse e Teclado",
                "tipo_pagamento": "PIX"
            }

            resultado = preencher_nota(driver, nota)
            assert "sucesso" in resultado.lower(), "Cadastro falhou!"

            time.sleep(1)
            testar_limpar(driver)

            print("\n✅ Todos os testes passaram!")

        finally:
            time.sleep(2)
            driver.quit()
