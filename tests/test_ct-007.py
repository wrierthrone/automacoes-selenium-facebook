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

ct = "ct-007"

def test_salvar_post():
    navegador = criar_navegador()

    try:
        fazer_login(navegador)

        time.sleep(5)

        menu_post = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR,
                "div[role='button'][aria-label^='Ações para este post']"
            ))
        )
        menu_post.click()

        time.sleep(1)
        
        opcao_salvar = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.XPATH, "//span[normalize-space()='Salvar post']"
            ))
        )
        opcao_salvar.click()

        time.sleep(1)

        botao_concluir = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "div[role='button'][aria-label='Concluir']"
            ))
        )
        botao_concluir.click()

        time.sleep(2)

        link_salvos = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "a[href*='facebook.com/saved/']"
            ))
        )
        link_salvos.click()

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
