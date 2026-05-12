from selenium.webdriver.common.by import By
from collections import Counter
import time

class Citacao:
    def __init__(self, elemento):
        self.texto = elemento.find_element  (By.CSS_SELECTOR, "span.text")      .text
        self.autor = elemento.find_element  (By.CSS_SELECTOR, "small.author")   .text
        self.link = elemento.find_element   (By.CSS_SELECTOR, "a")              .get_attribute("href")

        TagsSoltas = elemento.find_elements(By.CSS_SELECTOR, "a.tag")
        self.tags = [tag.text for tag in TagsSoltas]
    
    def print(self):
        print(f"{self.autor}")
        print(f"{self.texto}")
        print(f"{self.link}")
        for tag in self.tags:
            print(f"'{tag}'", end=", ") 

def Raspagem(navegador):
    citacoes = []
    while True:
        botoes = navegador.find_elements(By.CSS_SELECTOR, "li.next")
        time.sleep(1)

        quotes = navegador.find_elements(By.CSS_SELECTOR, "div.quote")
        
        for quote in quotes:
            citacao = Citacao(quote)
            citacoes.append(citacao)
            print(f"Citação de {citacao.autor} adicionada com sucesso")

        if(len(botoes) == 0):
            break
        botoes[0].find_element(By.CSS_SELECTOR, "a").click()
    return citacoes

def ExibirLista(lista):
    num = 1
    for item in lista:
        print(f"{num}")
        item.print()
        print("\n")
        num += 1

def ContarTags(lista):
    Tags = []
    for item in lista:
        Tags.extend(item.tags)
    contador = Counter(Tags)
    print("Tags mais usadas:")
    for tag, qtd in contador.most_common(10):
        print(f"{tag}: {qtd}")

def PesquisarTag(lista, tag):
    num = 1
    for item in lista:
        if(tag in item.tags):
            print(f"{num}")
            item.print()
            print("\n")
        num += 1

