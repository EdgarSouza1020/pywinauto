'''imports'''
from dotenv import load_dotenv
import os

load_dotenv()

CAMINHO_ERP = r"c:\ERP\erp.exe"

FATOR_ESPERA = float(os.environ.get("FATOR_ESPERA", "1.0"))
