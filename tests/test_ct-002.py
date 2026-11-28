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

ct = "ct-002"

def test_seguir_usuario():
    navegador = criar_navegador()

    try:
        fazer_login(navegador)

        time.sleep(5)

        campo_busca = navegador.find_element(By.CSS_SELECTOR, "input[type='search'][role='combobox']"
        )

        campo_busca.send_keys("Leo Messi")

        time.sleep(5)

        sugestao = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
            By.CSS_SELECTOR, "li[role='option'] a[href*='q=leo%20messi']"
            ))
        )

        sugestao.click()

        link_messi = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "a[href*='facebook.com/leomessi']"
            ))
        )
        link_messi.click()

        botao_seguir = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "div[role='button'][aria-label='Seguir']"
            ))
        )
        botao_seguir.click()

        # Captura a evidência de sucesso
        capturar_tela(navegador, ct, "sucesso")

    except Exception:
        # Captura a evidência de falha
        capturar_tela(navegador, ct, "falha")

        # Informa a falha ao pytest
        raise

    finally:
        fechar_navegador(navegador)
