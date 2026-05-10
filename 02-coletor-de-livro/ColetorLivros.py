from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from datetime import timedelta
import csv

inicio = time.time()
class Livro:
    def __init__(self, elemento):
        self.nome = elemento.find_element(By.CSS_SELECTOR, "h1").text
        self.preco = elemento.find_element(By.CSS_SELECTOR, '.price_color').text
        if ("in stock" in elemento.find_element(By.CSS_SELECTOR, '.instock.availability').text):
            self.dispo = "Disponível"
        else:
            self.dispo = "indisponível"

        MapaEstelar = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
        estrelas = elemento.find_element(By.CSS_SELECTOR, 'p.star-rating')
        classe_estrelas = estrelas.get_attribute("class")
        partes = classe_estrelas.split()
        valor = partes[1]
        self.ava = MapaEstelar.get(valor)
        
        self.link = navegador.current_url
        

navegador = webdriver.Chrome()

largura_tela = navegador.execute_script("return window.screen.availWidth;")
altura_tela = navegador.execute_script("return window.screen.availHeight;")
navegador.set_window_position(0, 0)
navegador.set_window_size(largura_tela // 2, altura_tela)
navegador.get("https://books.toscrape.com/")

links = []
n = 0
while True:
    botoes = navegador.find_elements(By.CSS_SELECTOR, "li.next")

    catalogos = navegador.find_elements(By.CSS_SELECTOR, "article.product_pod")
    links_temp = [c.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("href") for c in catalogos]
    links.extend(links_temp)

    if (len(botoes) == 0):
        break
    botoes[0].find_element(By.CSS_SELECTOR, "a").click()
    time.sleep(1)
    n += 1

livros = []
for link in links:
    navegador.get(link)
    catalogo = navegador.find_element(By.CSS_SELECTOR, 'div.col-sm-6.product_main')
    livro = Livro(catalogo)
    livros.append(livro)

num = 1
with open("livros.csv", "w", encoding="utf-8", newline="") as arquivo:
    escritor = csv.writer(arquivo)

    escritor.writerow(["Nome", "Preço", "Disponibilidade", "Avaliação", "Link"])
    for livro in livros:
        escritor.writerow([livro.nome, livro.preco, livro.dispo, livro.ava, livro.link])

print(f"\n{len(livros)} livros salvos em livros.csv")
fim = time.time()
duracao = timedelta(seconds = fim - inicio)
print(f"Tempo total: {duracao}\n")
