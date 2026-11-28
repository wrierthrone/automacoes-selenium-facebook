from funcoes import (
    capturar_tela,
    criar_navegador,
    fazer_login,
    fechar_navegador,
)

ct = "ct-001"

def test_login_com_sucesso():
    navegador = criar_navegador()

    try:
        fazer_login(navegador)
        
        # Captura a evidência de sucesso
        capturar_tela(navegador, ct, "sucesso")

    except Exception:
        # Captura a evidência de falha
        capturar_tela(navegador, ct, "falha")

        # Informa a falha ao pytest
        raise

    finally:
        fechar_navegador(navegador)
