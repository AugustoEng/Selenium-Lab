<div align="center">

# 03 · Coletor de Citações — Quotes to Scrape

**Raspagem paginada com código modularizado, logging e exportação para CSV**

<br>

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4.x-43B02A?style=flat-square&logo=selenium&logoColor=white)
![Status](https://img.shields.io/badge/Status-Concluído-2ea043?style=flat-square)
![Dificuldade](https://img.shields.io/badge/Dificuldade-Intermediário-orange?style=flat-square)
![Saída](https://img.shields.io/badge/Saída-CSV%20+%20Log-9cf?style=flat-square)

<br>

> Mini-projeto intermediário do **Selenium Lab**. Percorre **todas as páginas** do site Quotes to Scrape, extraindo de cada citação o texto, o autor, as tags e o link para a página do autor — gravando tudo num arquivo CSV. O destaque deste projeto é a **separação do código em dois módulos**: um orquestra a execução, o outro concentra a lógica de scraping reutilizável.

<br>

</div>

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

Dar um passo além do scraper "tudo num arquivo só" e introduzir **modularização**: separar a orquestração (abrir o navegador, configurar logging, medir tempo) da lógica de coleta (percorrer páginas, extrair dados, gravar CSV). Essa divisão deixa cada arquivo com uma responsabilidade clara, torna a lógica de scraping reutilizável e aproxima o código da forma como projetos reais são organizados — onde raramente tudo vive num único script.

---

## Site-alvo

[`https://quotes.toscrape.com/`](https://quotes.toscrape.com/) — sandbox criado especificamente para praticar web scraping.

É o site-irmão do Books to Scrape, mantido pela mesma equipe (Zyte/Scrapinghub). Apresenta uma coleção de citações famosas paginadas, cada uma com autor, tags temáticas e link para uma página de detalhes. A estrutura é estável e previsível, ideal pra exercitar paginação e extração de múltiplos campos por item — incluindo um campo que é uma **lista** (as tags).

---

## Conceitos Aplicados

| Conceito | Onde aparece no código |
|----------|------------------------|
| Modularização em dois arquivos | `ColetorQuotes.py` (orquestração) + `scrapers.py` (lógica) |
| Import de módulo próprio | `import scrapers` no arquivo principal |
| Logging compartilhado entre módulos | `logging.getLogger(__name__)` em ambos os arquivos |
| Paginação automática | Loop com clique em `li.next a` até não haver mais botão |
| Extração de campo múltiplo | `find_elements` nas tags + `", ".join(...)` para unir numa string |
| Tratamento de exceções | `WebDriverException`, `NoSuchElementException`, `StaleElementReferenceException` |
| Recuperação de elemento stale | Re-localização do botão "next" quando ele fica obsoleto |
| Exportação para CSV | `csv.writer` gravando os quatro campos de cada citação |
| `try` / `finally` | Garante o fechamento do navegador e o log de duração |
| Medição de tempo | `time.time()` + `timedelta` para reportar a duração total |

---

## Estrutura do Código

```
03-coletor-citacoes/
├── README.md
├── ColetorQuotes.py       ← Orquestração: navegador, logging, tempo, chamadas
├── scrapers.py            ← Lógica: classe Quote, coleta paginada, escrita do CSV
├── requirements.txt
├── quotes.csv             ← gerado em tempo de execução
└── coletor.log            ← gerado em tempo de execução
```

A separação em dois módulos é o coração deste projeto:

**`ColetorQuotes.py` — o orquestrador**
1. Configura o logging (formato com timestamp, nível, nome do módulo e mensagem; saída dupla para arquivo e console)
2. Abre o navegador dentro de um `try`, registrando falha crítica caso o Chrome não inicie
3. Posiciona a janela, navega para o site e delega o trabalho pesado ao módulo `scrapers`
4. No `finally`, reporta a duração total e fecha o navegador

**`scrapers.py` — a lógica reutilizável**
1. **Classe `Quote`** — encapsula os quatro campos de uma citação (texto, autor, tags, link)
2. **Função `ColetarQuotes`** — percorre todas as páginas, cria objetos `Quote` e devolve a lista
3. **Função `EscreverCSV`** — grava a lista coletada em `quotes.csv`

---

## Como Rodar

**Pré-requisitos:** Python 3.11+ e Google Chrome instalados.

A partir da raiz do `selenium-lab`:

```bash
cd 03-coletor-citacoes

python -m venv .venv
.\.venv\Scripts\activate            # Windows
source .venv/bin/activate           # Linux/macOS

pip install -r requirements.txt
python ColetorQuotes.py
```

> O ChromeDriver é resolvido automaticamente pela própria Selenium 4 via Selenium Manager. Ao final da execução, dois arquivos são gerados na pasta: `quotes.csv` (os dados) e `coletor.log` (o registro completo da execução).

---

## Saída Esperada

Durante a execução, o terminal e o arquivo de log exibem o progresso em tempo real:

```
2026-05-10 00:10:21 [INFO] [scrapers] | ==================================================
2026-05-10 00:10:21 [INFO] [scrapers] | Coletando Quotes
2026-05-10 00:10:22 [INFO] [scrapers] | Citação 1 coletada
2026-05-10 00:10:22 [INFO] [scrapers] | Citação 2 coletada
...
2026-05-10 00:10:25 [INFO] [scrapers] | Página 1 lida com sucesso
...
2026-05-10 00:10:40 [INFO] [scrapers] | CSV Finalizado
2026-05-10 00:10:40 [INFO] [__main__] | Tempo de execução: 0:00:19
```

E o `quotes.csv` resultante segue este formato:

```csv
Texto,Autor,Tags,Link
"The world as we have created it is a process of our thinking...",Albert Einstein,"change, deep-thoughts, thinking, world",https://quotes.toscrape.com/author/Albert-Einstein
"It is our choices, Harry, that show what we truly are...",J.K. Rowling,"abilities, choices",https://quotes.toscrape.com/author/J-K-Rowling
```

---

## Decisões Técnicas

**Separação em dois módulos**  
O projeto anterior (Coletor de Livros) concentrava orquestração e lógica num único arquivo. Aqui, dividi as responsabilidades: `ColetorQuotes.py` cuida do "ambiente" (abrir navegador, logging, medir tempo, fechar tudo no fim) e `scrapers.py` cuida do "trabalho" (extrair e gravar). Além de deixar cada arquivo mais legível, isso torna o `scrapers.py` reutilizável — outro script poderia importá-lo sem arrastar junto a lógica de inicialização do navegador.

**Logging que identifica a origem (`%(name)s`)**  
O formato do log inclui o nome do módulo que emitiu a mensagem. Como ambos os arquivos usam `logging.getLogger(__name__)`, as mensagens vindas do `scrapers.py` aparecem como `[scrapers]` e as do orquestrador como `[__main__]`. Num código modularizado, saber **de onde** veio cada log é tão importante quanto a mensagem em si.

**Tags como campo único separado por vírgula**  
Cada citação tem várias tags, que no HTML são elementos separados. Em vez de criar várias colunas, coletei todas com `find_elements` e as uni numa só string com `", ".join(...)`. Isso mantém o CSV com uma estrutura simples (uma linha por citação) sem perder a informação das tags.

**Recuperação de botão "stale"**  
Após clicar para mudar de página, o DOM se recarrega e a referência ao botão "next" pode ficar obsoleta (`StaleElementReferenceException`). Em vez de deixar isso derrubar a coleta, o código captura a exceção e **re-localiza** o botão antes de tentar novamente — uma técnica simples mas essencial em sites paginados.

**Captura da falha de inicialização do navegador**  
A abertura do Chrome fica num `try` próprio que registra um log `critical` e re-lança a exceção se algo der errado. Faz sentido separar isso: se o navegador nem abre, não adianta seguir — mas o erro precisa ficar registrado no log antes de o programa parar.

**Encerramento garantido com `finally`**  
Assim como no projeto anterior, o `finally` assegura que `navegador.quit()` seja sempre chamado e que a duração total seja registrada, independentemente de a coleta ter terminado normalmente ou falhado no meio.

---

## O Que Aprendi

- Como dividir um programa em módulos com responsabilidades distintas e importar código próprio com `import`
- Por que `logging.getLogger(__name__)` é a forma idiomática de configurar logs — e como o nome do módulo aparece automaticamente em cada mensagem
- Como extrair um campo que contém múltiplos valores (as tags) e consolidá-lo numa única string
- A diferença entre tratar a falha de abrir o navegador (crítica, interrompe tudo) e a falha de extrair uma citação (recuperável, segue adiante)
- Como reagir a um `StaleElementReferenceException` re-localizando o elemento em vez de abortar
- Que separar orquestração de lógica deixa o código mais legível e a parte de scraping reutilizável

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

<sub>Terceira parada do caderno de automação · 2026</sub>

</div>