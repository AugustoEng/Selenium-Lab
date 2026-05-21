from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import (
    NoSuchElementException,
    TimeoutException,
    StaleElementReferenceException,
    WebDriverException,
)
import time
from datetime import timedelta
import csv
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] Linha: %(lineno)s | %(message)s',
    handlers=[
        logging.FileHandler('coletor.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
log = logging.getLogger(__name__)

#& Definição da Classe Livro 
class Livro:
    MapaEstelar = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

    def __init__(self, elemento, url):
        self.nome = elemento.find_element(By.CSS_SELECTOR, "h1").text
        self.preco = elemento.find_element(By.CSS_SELECTOR, '.price_color').text
        
        texto_dispo = elemento.find_element(By.CSS_SELECTOR, ".instock.availability").text
        self.dispo = "Disponível" if "in stock" in texto_dispo.lower() else "Indisponível"

        estrelas = elemento.find_element(By.CSS_SELECTOR, 'p.star-rating')
        valor = estrelas.get_attribute("class").split()[1]
        self.ava = self.MapaEstelar.get(valor)
        
        self.link = url
        
#& Coleta todos os links de todas as paginas e retorna a lista de URLs
def coletar_links(navegador):
    links = []
    pagina = 0

    while True:
        pagina += 1
        try:
            catalogos = navegador.find_elements(By.CSS_SELECTOR, "article.product_pod")
            links_pagina = [c.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("href") for c in catalogos]
            links.extend(links_pagina)
            log.info(f"Página {pagina}: {len(links_pagina)} links coletados (Total: {len(links)})")
            botoes = navegador.find_elements(By.CSS_SELECTOR, "li.next a")
            if not botoes:
                log.info("Última página alcançada")
                break

            botoes[0].click()
            time.sleep(0.5)
        
        except StaleElementReferenceException:      #& elemento ficou "obsoleto" após mudança no DOM   
            log.warning(f"Stale element na página {pagina}")
            time.sleep(2)
            continue

        except WebDriverException as e:             #& Erro genérico de crash no navegador ou conexão perdida
            log.error(f"Erro no navegador na página {pagina}: {e}")
            break

    return links

#& Acessa os links e retorna um objeto livro
def coletar_livro(navegador, link, max_tentativas=2):
    for tentativa in range(max_tentativas):
        try:
            navegador.get(link)
            time.sleep(0.5)
            catalogo = navegador.find_element(By.CSS_SELECTOR, "div.col-sm-6.product_main")
            return Livro(catalogo, navegador.current_url)
        
        except NoSuchElementException as e:
            log.warning(f"Elemento não encontrado em {link} (Tentativa {tentativa + 1}): {e}")
            time.sleep(1)
        
        except TimeoutException:
            log.warning(f"Timeout em {link} (tentativa {tentativa + 1})")
            time.sleep(1)

        except WebDriverException as e:
            log.error(f"Erro do navegador em {link}: {e}")
            return None
    log.error(f"Desistind de {link} após {max_tentativas} tentativas")
    return None

inicio = time.time()       
#& Abrindo navegador
navegador = webdriver.Chrome()

try:
    largura_tela = navegador.execute_script("return window.screen.availWidth;")
    altura_tela = navegador.execute_script("return window.screen.availHeight;")
    navegador.set_window_position(0, 0)
    navegador.set_window_size(largura_tela // 2, altura_tela)

    navegador.get("https://books.toscrape.com/")

    log.info("="*50)
    log.info("Fase de Coleta de Links")
    log.info("="*50)
    links = coletar_links(navegador)
    log.info(f"Total de links coletados: {len(links)}\n")

    livros = []
    erros = 0

    with open("livros.csv", "w", encoding="utf-8", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["Nome", "Preço", "Disponibilidade", "Avaliação", "Link"])

        for i, link in enumerate(links, start=1):
            livro = coletar_livro(navegador, link)

            if livro is None:
                erros += 1
                continue
            
            livros.append(livro)
            escritor.writerow([livro.nome, livro.preco, livro.dispo, livro.ava, livro.link])
            arquivo.flush

            log.info(f"[{i}/{len(links)}] {livro.nome}")
except KeyboardInterrupt:
    log.warning("Coleta interrompida pelo usuário")

except Exception as e:
    log.error(f"Erro crítico: {type(e).__name__}: {e}")

finally:
    navegador.quit()

    duracao = timedelta(seconds=int(time.time() - inicio))
    log.inf("="*50)
    log.info(f"Tempo total: {duracao}")
    log.info(f"Livros coletados: {len(livros)}")
    log.info(f"Erros: {erros}")
    log.inf("="*50)
