<div align="center">

# 01 · Coletor de Manchetes — BBC Brasil

**Extração e listagem de manchetes da homepage da BBC News Brasil**

<br>

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4.x-43B02A?style=flat-square&logo=selenium&logoColor=white)
![Status](https://img.shields.io/badge/Status-Concluído-2ea043?style=flat-square)
![Dificuldade](https://img.shields.io/badge/Dificuldade-Iniciante-blue?style=flat-square)

<br>

> Mini-projeto inicial do **Selenium Lab**. Abre a homepage da BBC News Brasil, localiza todos os links de manchete, modela cada um como um objeto Python e imprime no terminal o título e a URL de cada notícia, com um contador total ao final.

<br>

</div>

---

![Demo da automação](./demo.gif)

---

## Índice

- Objetivo
- Site-alvo
- Conceitos Aplicados
- Estrutura do Código
- Como Rodar
- Saída Esperada
- Decisões Técnicas
- O Que Aprendi
- Próximos Passos
- Autor

---

## Objetivo

Praticar o ciclo completo mais elementar de uma automação com Selenium: **abrir o navegador → carregar uma página real → localizar elementos pelo seletor CSS → extrair dados e modelá-los como objetos Python**. É o "olá, mundo" do scraping com Selenium, mas usando um site real em vez de um sandbox didático — isso obriga a lidar com seletores menos previsíveis e estrutura de página de produção.

---

## Site-alvo

[`https://www.bbc.com/portuguese`](https://www.bbc.com/portuguese) — homepage da BBC News Brasil.

Foi escolhida por três motivos:

- É pública e não requer autenticação
- Tem um padrão claro de links de manchete repetidos várias vezes na página, ideal pra `find_elements`
- Atualiza diariamente, então nenhum teste é "decorável" — o número de manchetes e seus títulos mudam a cada execução

---

## Conceitos Aplicados

| Conceito | Onde aparece no código |
|----------|------------------------|
| `webdriver.Chrome()` | Inicialização do navegador |
| `find_elements` + `By.CSS_SELECTOR` | Localização múltipla via classe CSS |
| `.text` e `get_attribute("href")` | Extração do texto visível e do atributo `href` |
| `execute_script` | Execução de JavaScript pra obter dimensões da tela |
| `set_window_position` / `set_window_size` | Posicionamento controlado da janela do Chrome |
| Classe Python com `__init__` e `__repr__` | Modelagem dos dados extraídos como objetos `Manchete` |
| `time.sleep` | Espera após carregar a página e cadência da saída |

---

## Estrutura do Código

```
01-coletor-manchetes/
├── README.md
├── ColetorManchetes.py
├── demo.gif
└── requirements.txt
```

O arquivo `ColetorManchetes.py` é dividido em **quatro blocos comentados** com tags `# TODO`:

1. **Importação** — `selenium.webdriver`, `By` e `time`
2. **Definição da classe `Manchete`** — encapsula `texto` e `link` de cada manchete; `__repr__` customiza o print
3. **Abertura do navegador e site** — posiciona o Chrome na metade esquerda da tela e navega pra BBC
4. **Coleta e exibição** — itera sobre os elementos, cria objetos `Manchete` e imprime título + URL no terminal

---

## Como Rodar

**Pré-requisitos:** Python 3.11+ e Google Chrome instalados.

A partir da raiz do `selenium-lab`:

```bash
cd 01-coletor-manchetes

python -m venv .venv
.\.venv\Scripts\activate            # Windows
source .venv/bin/activate           # Linux/macOS

pip install -r requirements.txt
python ColetorManchetes.py
```

> O `requirements.txt` deste projeto contém apenas `selenium`. O ChromeDriver é resolvido automaticamente pela própria Selenium 4 via Selenium Manager.

---

## Saída Esperada

A janela do Chrome abre na metade esquerda da tela, navega pra BBC, e o terminal exibe algo nesse formato:

```
Total de Manchetes: 23

0
        ⨽ Brasil registra recorde de exportações em 2026
        ⨽ https://www.bbc.com/portuguese/articles/...
1
        ⨽ Por que a inflação europeia preocupa analistas
        ⨽ https://www.bbc.com/portuguese/articles/...
...
```

> O número total e os títulos variam a cada execução — a BBC atualiza a homepage continuamente.

---

## Decisões Técnicas

**Posicionamento manual da janela em vez de `maximize_window()`**  
A versão original do script maximizava o Chrome, mas isso atrapalhava a gravação do GIF de demonstração (cobria o terminal). Troquei por uma leitura via `execute_script` das dimensões reais da tela, posicionando o navegador na metade esquerda e deixando a metade direita livre pro terminal. Como bônus, é possível acompanhar visualmente o que o script está fazendo sem precisar alternar janelas.

**`time.sleep(0.5)` entre cada print**  
Não tem função lógica — é puramente cosmético, pra dar ritmo à saída no terminal e fazer cada manchete aparecer em sequência no GIF, em vez de tudo despejado de uma vez. Em uso real, seria removido.

**Seletor pela classe gerada (`css-1i4ie53 eq53xv90`)**  
A BBC usa nomes de classe ofuscados/auto-gerados, que mudam quando o site sofre redeploy. Funciona perfeitamente no momento atual, mas é uma decisão **conscientemente frágil** — se o script parar de retornar manchetes, basta reinspecionar a página e atualizar o seletor. Lidar com seletores melhores faz parte do roadmap.

---

## O Que Aprendi

- O ciclo básico do Selenium: instanciar driver, navegar, localizar, extrair
- A diferença entre `find_element` (singular) e `find_elements` (plural, retorna lista)
- Como `.text` e `get_attribute(...)` se complementam pra capturar conteúdo visível e metadados
- Que `execute_script` abre uma porta interessante pra interagir com JavaScript do navegador, não só com elementos HTML
- O peso do `__repr__` pra debug — uma classe sem ele imprime `<__main__.Manchete object at 0x...>`, com ele imprime algo legível
- Que CSS Selectors em sites reais são bem menos amigáveis que em páginas didáticas — classes auto-geradas, multiplicidade, mudanças constantes

---

## Autor

<div align="center">

| Nome |
|------|
| Guilherme Augusto dos Santos |

**Curso:** Engenharia de Software · Universidade Católica de Brasília  
**Repositório-pai:** [selenium-lab](../README.md)

</div>

---

<div align="center">

<sub>Primeira parada do caderno de automação · 2026</sub>

</div>