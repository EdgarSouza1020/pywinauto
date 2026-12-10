'''imports'''
from dotenv import load_dotenv
import time
from app import config
load_dotenv()



def esperar(segundos: float) -> float:
    '''Multiplica os segundos pelo valor da variável de ambiente FATOR_ESPERA e aguarda'''
    tempo = segundos * config.FATOR_ESPERA
    time.sleep(tempo)
    return tempo
