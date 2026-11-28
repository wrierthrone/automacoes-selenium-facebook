import time

from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from funcoes import (
    capturar_tela,
    criar_navegador,
    fazer_login,
    fechar_navegador,
)

ct = "ct-006"

def test_chat():
    navegador = criar_navegador()

    try:
        fazer_login(navegador)

        botao_nova_mensagem = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "div[role='button'][aria-label='Nova mensagem']"
            ))
        )
        botao_nova_mensagem.click()

        time.sleep(2)

        contato = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.XPATH,
                    "//span[normalize-space()='Flavio Automatico']"
                    "/ancestor::*[@role='option' or @role='button' or @role='listitem'][1]"
            ))
        )
        contato.click()

        time.sleep(2)

        campo_mensagem = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "div[role='textbox'][aria-label='Escreva uma mensagem']"
            ))
        )
        campo_mensagem.click()
        campo_mensagem.send_keys("Olá!" + Keys.ENTER)

        time.sleep(2)
        
        # Captura a evidência de sucesso
        capturar_tela(navegador, ct, "sucesso")

    except Exception:
        # Captura a evidência de falha
        capturar_tela(navegador, ct, "falha")

        # Informa a falha ao pytest
        raise

    finally:
        fechar_navegador(navegador)
