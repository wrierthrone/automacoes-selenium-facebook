import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

from funcoes import (
    capturar_tela,
    criar_navegador,
    fazer_login,
    fechar_navegador,
)

ct = "ct-003"

def test_reels():
    navegador = criar_navegador()

    try:
        fazer_login(navegador)

        time.sleep(5)

        aba_reels = WebDriverWait(navegador, 10).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, "a[aria-label='Reels'][href^='/reel/']"
            ))
        )
        aba_reels.click()

        ActionChains(navegador).send_keys(Keys.ARROW_DOWN).perform()

        for _ in range(5):
            ActionChains(navegador).send_keys(Keys.ARROW_DOWN).perform()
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
