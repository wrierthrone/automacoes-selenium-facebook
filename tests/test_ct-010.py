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

ct = "ct-010"

def test_encontrar_amigos():
    navegador = criar_navegador()

    try:
        fazer_login(navegador)

        time.sleep(5)
        
        link_amigos = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "a[href='/friends/']"
            ))
        )
        link_amigos.click()
        cartoes = WebDriverWait(navegador, 10).until(
            EC.presence_of_all_elements_located((
                By.CSS_SELECTOR, "div[role='listitem'][style*='min-width']"
            ))
        )

        time.sleep(5)
        
        primeiro_cartao = cartoes[0]

        link_perfil = primeiro_cartao.find_element(
            By.CSS_SELECTOR, "a[href*='/friends/suggestions/?profile_id=']"
        )

        link_perfil.click()

        time.sleep(5)

        capturar_tela(navegador, ct, "sucesso")

    except Exception:
        # Captura a evidência de falha
        capturar_tela(navegador, ct, "falha")

        # Informa a falha ao pytest
        raise

    finally:

        fechar_navegador(navegador)
