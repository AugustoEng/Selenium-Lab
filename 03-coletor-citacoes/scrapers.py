from selenium.webdriver.common.by import By
from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException, 
)
import time
import logging
import csv

log = logging.getLogger(__name__)

class Quote:
    def __init__(self, elemento):
        self.texto  = elemento.find_element(By.CSS_SELECTOR, "span.text").text
        self.autor  = elemento.find_element(By.CSS_SELECTOR, "small.author").text
        self.about  = elemento.find_element(By.CSS_SELECTOR, "span a").get_attribute("href")
        tags = elemento.find_elements(By.CSS_SELECTOR, "div.tags a.tag")
        self.tags = ", ".join([t.text for t in tags])

def ColetarQuotes(navegador):
    log.info("=" * 50)
    log.info("Coletando Quotes")
    log.info("=" * 50)
    
    quotes = []
    pagina = 0
    num = 0
    while True:
        pagina += 1
        botoes = navegador.find_elements(By.CSS_SELECTOR, "li.next a")
        lista = navegador.find_elements(By.CSS_SELECTOR, "div.quote")
        
        for item in lista:
            try:
                quote = Quote(item)
                quotes.append(quote)
                num += 1
                log.info(f"Citação {num} coletada")

            except NoSuchElementException as e:
                log.warning(f"Citação ignorada (Estrutura inesperada) {e}")
                continue
        log.info(f"Página {pagina} lida com sucesso\n")
        if(len(botoes) == 0):
            break
        
        try:
            botoes[0].click()
            time.sleep(0.5)
        except StaleElementReferenceException:
            log.warning(f"Botão 'next' ficou stale na página {pagina}, tentando re-localizar")
            botoes = navegador.find_elements(By.CSS_SELECTOR, "li.next a")
            if botoes:
                botoes[0].click()
                time.sleep(0.5)

    return quotes

def EscreverCSV(lista):
    num = 0
    with open("quotes.csv", "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["Texto", "Autor", "Tags", "Link"])
        for item in lista:
            escritor.writerow([item.texto, item.autor, item.tags, item.about])
            num += 1
            log.info(f"Citação {num}/{len(lista)} Adicionada")
        log.info(f"CSV Finalizado")
