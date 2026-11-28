import os
import time
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL_FACEBOOK = "https://www.facebook.com/"

def criar_navegador():
    navegador = webdriver.Chrome()
    navegador.maximize_window()
    return navegador

def fazer_login(navegador):

    email = "flavio.a3.2026@gmail.com"
    senha = "flavio.pneu2026"

    navegador.get(URL_FACEBOOK)

    campo_email = WebDriverWait(navegador, 10).until(
        EC.element_to_be_clickable((By.NAME, "email"))
    )
    campo_email.send_keys(email)

    campo_senha = navegador.find_element(By.NAME, "pass")
    campo_senha.send_keys(senha)

    botao_login = navegador.find_element(By.CSS_SELECTOR, "[aria-label='Entrar']")
    botao_login.click()

    WebDriverWait(navegador, 40).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[aria-label='Seu perfil']")
        )
    )

def fechar_navegador(navegador):
    print("\nO navegador será fechado em 5 segundos...")
    time.sleep(5)
    navegador.quit()


def capturar_tela(navegador, ct, resultado):
    pasta_raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    pasta_evidencias = os.path.join(pasta_raiz, "evidencias")
    os.makedirs(pasta_evidencias, exist_ok=True)

    data_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    caminho_imagem = os.path.join(
        pasta_evidencias,
        f"{ct}_{resultado}_{data_hora}.png"
    )

    imagem_salva = navegador.save_screenshot(caminho_imagem)

    if imagem_salva:
        print(f"\nEvidência salva em: {caminho_imagem}")
    else:
        print("\nNão foi possível salvar a evidência.")
