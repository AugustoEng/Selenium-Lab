
# TODO IMPORTA MANCHETES

from selenium import webdriver              # & Web Driver para se comunicar com o navegador
from selenium.webdriver.common.by import By # & Lista de parâmetros para o find_elements
import time

# TODO DEFINE CLASSE MANCHETE

class Manchete:
    def __init__(self, elemento):                   # & Diz quais os parâmetros para a Classe
        self.texto = elemento.text                  # & Abre o elemento já selecionado, destrincha e pega o texto
        self.link = elemento.get_attribute("href")  # & Mesma coisa, porém com o atributo "href" do elemento
# *                                                                                        ⨽ Para onde o link aponta
    def __repr__(self):                             # & Esse Dunder define como o sistema vai representar a Classe  num print, por exemplo 
        return f"Manchete({self.texto[:30]}...)\n"  # & Ao printar o objeto, retornará nesta formatação exata
    
# TODO ABRE O NAVEGADOR E SITE

navegador = webdriver.Chrome()                  # & Define o navegador usado
# navegador.maximize_window()                    # & Maximaliza a tela
# Pega a largura e altura da tela do usuário
largura_tela = navegador.execute_script("return window.screen.availWidth;")
altura_tela = navegador.execute_script("return window.screen.availHeight;")

# Posiciona à esquerda, ocupando metade da largura
navegador.set_window_position(0, 0)
navegador.set_window_size(largura_tela // 2, altura_tela)                     
navegador.get("https://www.bbc.com/portuguese") # & Direciona-se para a URL
time.sleep(1)

# TODO PROCURAR E ARMAZENAR ELEMENTOS

elementos = navegador.find_elements(By.CSS_SELECTOR, 'a[class="css-1i4ie53 eq53xv90"]') 
# &                   ⨽ Procura por elementoS        ⨽ Procura por um link que siga o parâmetro entre colchetes (Classe tal)

manchetes = []                      # & Cria uma lista vazia que receberá todos os nossos elementos
for elemento in elementos:
    manchete = Manchete(elemento)   # & Cria um novo objeto Manchete a cada iteração
    manchetes.append(manchete)      # & Adiciona o objeto à lista (mantendo viva sua referência)
                                    # & A variável 'manchete' é reaproveitada, mas os objetos continuam existindo dentro da lista — um por iteração 
print(f"Total de Manchetes: {len(manchetes)}")

# TODO PRINTAR OBJETOS ARMAZENADOS

num = 0
for manchete in manchetes:          # & For para cada elemento dentro da lista manchetes
    print(f"\n{num}")               # & Um contador básico
    print(f"\t⨽ {manchete.texto}")
    print(f"\t⨽ {manchete.link}")
    num += 1
    time.sleep(0.5)