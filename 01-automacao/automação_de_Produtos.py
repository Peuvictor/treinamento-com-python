import pyautogui  # pip install pyautogui
import time
import pandas as pd
import math

# ==========================================
# CONFIGURAÇÕES GLOBAIS
# ==========================================
pyautogui.PAUSE = 0.3
URL_SISTEMA = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# Coordenadas (Ajuste conforme sua tela usando o pegar_posicao.py)
COORD_LOGIN = (685, 451)
COORD_BOTAO_LOGIN = (955, 638)
COORD_PRIMEIRO_CAMPO = (653, 294)

# ==========================================
# MÉTODOS (SERVICES)
# ==========================================
def iniciar_navegador(url):
    """Abre o Chrome e acessa a URL fornecida."""
    pyautogui.press("win")
    pyautogui.write("chrome")
    pyautogui.press("enter")
    time.sleep(2)
    pyautogui.write(url)
    pyautogui.press("enter")
    time.sleep(3)

def realizar_login(email, senha):
    """Executa o fluxo de autenticação."""
    pyautogui.click(x=COORD_LOGIN[0], y=COORD_LOGIN[1])
    pyautogui.write(email)
    pyautogui.press("tab")
    pyautogui.write(senha)
    pyautogui.click(x=COORD_BOTAO_LOGIN[0], y=COORD_BOTAO_LOGIN[1])
    time.sleep(3)

def processar_cadastros(caminho_csv):
    """Lê a base de dados e itera sobre os produtos, preenchendo o formulário dinamicamente."""
    tabela = pd.read_csv(caminho_csv)

    # Definimos a ordem exata das colunas do formulário
    colunas_form = ["codigo", "marca", "tipo", "categoria", "preco_unitario", "custo"]

    for linha in tabela.index:
        pyautogui.click(x=COORD_PRIMEIRO_CAMPO[0], y=COORD_PRIMEIRO_CAMPO[1])

        # Loop inteligente para preencher os campos contínuos
        for coluna in colunas_form:
            valor = str(tabela.loc[linha, coluna])
            pyautogui.write(valor)
            pyautogui.press("tab")

        # Tratamento específico para o campo 'obs' que pode vir vazio (NaN no Pandas)
        obs = tabela.loc[linha, "obs"]
        if not pd.isna(obs):
            pyautogui.write(str(obs))

        # Envia o formulário e reseta a tela
        pyautogui.press("tab")
        pyautogui.press("enter")
        pyautogui.scroll(5000) # Scroll positivo rola para cima

# ==========================================
# EXECUÇÃO PRINCIPAL
# ==========================================
if __name__ == "__main__":
    iniciar_navegador(URL_SISTEMA)
    realizar_login("peuvictor22@gmail.com", "123456")
    processar_cadastros("produtos.csv")
