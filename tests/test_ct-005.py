import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from funcoes import (
    capturar_tela,
    criar_navegador,
    fazer_login,
    fechar_navegador,
)

ct = "ct-005"

def test_marketplace():
    navegador = criar_navegador()

    try:
        fazer_login(navegador)

        time.sleep(5)

        link_mercado = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "a[href*='facebook.com/marketplace/']"
            ))
        )
        link_mercado.click()

        WebDriverWait(navegador, 15).until(EC.url_contains("/marketplace"))
        time.sleep(2)

        texto_pagina = navegador.find_element(By.TAG_NAME, "body").text
        assert "O Marketplace não está disponível para você" not in texto_pagina, \
            "Marketplace indisponível para esta conta"

        capturar_tela(navegador, ct, "sucesso")

    except Exception:
        capturar_tela(navegador, ct, "falha")
        raise

    finally:
        fechar_navegador(navegador)