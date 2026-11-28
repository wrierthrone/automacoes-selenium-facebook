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

ct = "ct-004"

def test_post():
    navegador = criar_navegador()

    try:
        fazer_login(navegador)

        botao_post = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//div[@role='button'][.//span[contains(normalize-space(), 'No que você está pensando')]]"
            ))
        )
        botao_post.click()

        campo_texto = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "div[role='dialog'] div[role='textbox'][contenteditable='true']"
            ))
        )
        campo_texto.click()
        
        texto_post = "Neque porro quisquam est qui dolorem ipsum quia dolor sit amet, consectetur, adipisci velit..."
        
        campo_texto.send_keys(texto_post)

        assert texto_post in campo_texto.text

        botao_postar = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "div[role='dialog'] div[role='button'][aria-label='Postar']"
            ))
        )
        botao_postar.click()

        time.sleep(5)

        link_perfil = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "a[href*='profile.php?id=61595253177947']"
            ))
        )
        link_perfil.click()

        navegador.refresh()

        time.sleep(3)

        navegador.execute_script("window.scrollTo(0, document.body.scrollHeight);")

        post = WebDriverWait(navegador, 15).until(
            EC.visibility_of_element_located((
                By.XPATH,
                f"//div[@data-ad-rendering-role='story_message'][contains(normalize-space(.), '{texto_post}')]"
            ))
        )
        assert post.is_displayed()
        
        # Captura a evidência de sucesso
        capturar_tela(navegador, ct, "sucesso")

    except Exception:
        # Captura a evidência de falha
        capturar_tela(navegador, ct, "falha")

        # Informa a falha ao pytest
        raise

    finally:
        fechar_navegador(navegador)
