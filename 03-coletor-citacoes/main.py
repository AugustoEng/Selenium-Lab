from selenium import webdriver
from datetime import timedelta
import csv
import scrapers
from scrapers import Raspagem

navegador = webdriver.Chrome()
navegador.get("https://quotes.toscrape.com/")

citacoes = Raspagem(navegador)

if(len(citacoes) > 0):
    print("\nArmazenados com sucesso")
    scrapers.ExibirLista(citacoes)
    scrapers.ContarTags(citacoes)