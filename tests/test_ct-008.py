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

ct = "ct-008"

def test_notificacao():
    navegador = criar_navegador()

    try:
        fazer_login(navegador)

        botao_notificacoes = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR,
                "div[role='button'][aria-label^='Notificações']:not([aria-hidden='true'])"
            ))
        )
        botao_notificacoes.click()

        time.sleep(5)
        
        # Captura a evidência de sucesso
        capturar_tela(navegador, ct, "sucesso")

    except Exception:
        # Captura a evidência de falha
        capturar_tela(navegador, ct, "falha")

        # Informa a falha ao pytest
        raise

    finally:
       fechar_navegador(navegador)