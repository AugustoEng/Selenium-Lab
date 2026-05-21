from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import WebDriverException
import time
from datetime import timedelta
import logging
import scrapers

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] [%(name)s] | %(message)s',
    handlers=[
        logging.FileHandler('coletor.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
log = logging.getLogger(__name__)

try:
    inicio = time.time()
    navegador = webdriver.Chrome()
except WebDriverException as e:
    log.critical(f"Navegador enfrentou problemas ao abrir - {e}")
    raise
try:  
    largura_tela = navegador.execute_script("return window.screen.availWidth;")
    altura_tela = navegador.execute_script("return window.screen.availHeight;")
    navegador.set_window_position(0, 0)
    navegador.set_window_size(largura_tela // 2, altura_tela)

    navegador.get("https://quotes.toscrape.com/")

    lista = scrapers.ColetarQuotes(navegador)
    scrapers.EscreverCSV(lista)
finally:
    duracao = timedelta(seconds=int(time.time() - inicio))
    log.info(f"Tempo de execução: {duracao}")
    navegador.quit()

