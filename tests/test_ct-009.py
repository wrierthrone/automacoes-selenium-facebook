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

ct = "ct-009"

def test_compartilhar_post():
    navegador = criar_navegador()

    try:
        fazer_login(navegador)

        time.sleep(3)

        navegador.execute_script("window.scrollBy(0, 1500);")

        time.sleep(3)

        botao_compartilhar = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR,
                "div[role='button'][aria-label^='Compartilhar o post']"
                ))
        )
        botao_compartilhar.click()

        contato = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR,  
            "div[aria-label='Enviar para Flavio Automatico pelo Messenger']"
            ))
        )
        contato.click()


        botao_enviar = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "div[role='button'][aria-label='Enviar']"
            ))
        )
        botao_enviar.click()

        time.sleep(4)

        # Captura a evidência de sucesso
        capturar_tela(navegador, ct, "sucesso")

    except Exception:
        # Captura a evidência de falha
        capturar_tela(navegador, ct, "falha")

        # Informa a falha ao pytest
        raise

    finally:
        fechar_navegador(navegador)
