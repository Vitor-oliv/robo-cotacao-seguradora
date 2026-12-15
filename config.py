"""
Configurações do Robô de Conferência de Estoque
===============================================
"""
import os

# --- CONFIGURAÇÕES DO NAVEGADOR ---
HEADLESS_MODE = False  # False = Abre o Chrome visível para você ver o robô trabalhando
TIMEOUT_PADRAO = 15    # Tempo máximo de espera por elementos (segundos)
DELAY_ENTRE_ACOES = 1  # Pausa entre cliques para o site não travar

# --- CREDENCIAIS (lidas do arquivo .env, nunca escritas aqui) ---
from dotenv import load_dotenv
load_dotenv()

SEGURADORA_URL = os.getenv("SEGURADORA_URL", "")
SEGURADORA_EMPRESA = os.getenv("SEGURADORA_EMPRESA", "")
SEGURADORA_LOGIN = os.getenv("SEGURADORA_LOGIN", "")
SEGURADORA_SENHA = os.getenv("SEGURADORA_SENHA", "")

# --- API DE ESTOQUE ---
API_ENDPOINT = os.getenv("ESTOQUE_API_URL", "")
API_KEY = os.getenv("ESTOQUE_API_KEY", "")
API_COD_CLI = os.getenv("ESTOQUE_COD_CLI", "")

# --- SELETORES DO SITE ---
SELETORES = {
    "campo_empresa": "#iptPainel_empresa",
    "campo_login": "#iptPainel_login",
    "campo_senha": "#iptPainel_senha",
    "botao_entrar": "button[type='submit']",
    
    # Tabela de Peças
    "id_partnumber_prefix": "partnumber_",
    "id_checkbox_prefix": "sequencia_",

    # NOVOS SELETORES PARA DESCONTO
    "estado": "body > center:nth-child(25 ) > div > div:nth-child(10) > div.box-generico",
    "marca": "body > center:nth-child(25) > div > div:nth-child(8) > div.box-generico",
    "campo_desconto": "#desconto_repl",
    "botao_aplicar_desconto": "#bt_replica_desconto"
}

# --- TABELA DE DESCONTOS (Marca / Estado) ---
# Valores de EXEMPLO. Ajuste para a sua política comercial.
TABELA_DESCONTOS = {
    "MARCA_A": {"SP": 30.00, "OUTROS": 28.00},
    "MARCA_B": {"SP": 25.00, "OUTROS": 22.00},
    "MARCA_C": {"SP": 20.00, "OUTROS": 18.00},
}

# --- DIRETÓRIOS ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(BASE_DIR, "logs")
RELATORIO_DIR = os.path.join(BASE_DIR, "relatorios")
PERFIL_CHROME_DIR = os.path.join(BASE_DIR, "perfil_robo")

# Cria as pastas se não existirem
os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(RELATORIO_DIR, exist_ok=True)
os.makedirs(PERFIL_CHROME_DIR, exist_ok=True)
