<div align="center">

# 02 · Coletor de Livros — Books to Scrape

**Raspagem paginada de catálogo completo com logging, retry e exportação para CSV**

<br>

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4.x-43B02A?style=flat-square&logo=selenium&logoColor=white)
![Status](https://img.shields.io/badge/Status-Concluído-2ea043?style=flat-square)
![Dificuldade](https://img.shields.io/badge/Dificuldade-Intermediário-orange?style=flat-square)
![Saída](https://img.shields.io/badge/Saída-CSV%20+%20Log-9cf?style=flat-square)

<br>

> Mini-projeto intermediário do **Selenium Lab**. Percorre **todas as páginas** do catálogo de Books to Scrape, coleta o link de cada livro, visita um a um para extrair nome, preço, disponibilidade e avaliação, e grava tudo num arquivo CSV — com logging estruturado, tentativas automáticas em caso de falha e encerramento seguro do navegador.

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

Sair do scraping de "uma página só" e construir um coletor **completo e resiliente**: capaz de navegar por dezenas de páginas, sobreviver a falhas pontuais, registrar o que acontece e entregar os dados num formato estruturado e reaproveitável. É a transição do script didático para algo que se aproxima de uma ferramenta de produção — onde robustez importa tanto quanto fazer funcionar.

---

## Site-alvo

[`https://books.toscrape.com/`](https://books.toscrape.com/) — sandbox criado especificamente para praticar web scraping.

Diferente do projeto de manchetes (que usava um site real e volátil), aqui o alvo é um ambiente **estável e controlado**: 1000 livros fictícios distribuídos em 50 páginas de 20 itens cada. A estrutura nunca muda, o que o torna ideal pra exercitar paginação e coleta em larga escala sem o risco de seletores quebrarem no meio do caminho.

---

## Conceitos Aplicados

| Conceito | Onde aparece no código |
|----------|------------------------|
| Scraping em duas fases | `coletar_links` reúne todas as URLs antes de `coletar_livro` visitá-las |
| Paginação automática | Loop com clique em `li.next a` até a última página |
| Módulo `logging` | Configuração com saída simultânea para arquivo (`coletor.log`) e console |
| Tratamento de exceções | `NoSuchElementException`, `TimeoutException`, `StaleElementReferenceException`, `WebDriverException` |
| Retry com tentativas | Parâmetro `max_tentativas` em `coletar_livro` |
| Exportação para CSV | `csv.writer` gravando linha a linha em `livros.csv` |
| Atributo de classe | `MapaEstelar` converte avaliação textual (`"Three"`) em número (`3`) |
| Parsing de atributo HTML | `get_attribute("class").split()[1]` extrai a nota da classe CSS |
| `try` / `except` / `finally` | Garante o fechamento do navegador mesmo em caso de erro |
| `KeyboardInterrupt` | Permite interromper a coleta manualmente sem corromper a saída |
| Medição de tempo | `time.time()` + `timedelta` para reportar a duração total |

---

## Estrutura do Código

```
02-coletor-livros/
├── README.md
├── ColetorLivros.py
├── requirements.txt
├── livros.csv          ← gerado em tempo de execução
└── coletor.log         ← gerado em tempo de execução
```

O arquivo `ColetorLivros.py` é organizado em camadas bem separadas:

1. **Configuração de logging** — define formato (timestamp, nível, linha, mensagem) e dois destinos: arquivo e console
2. **Classe `Livro`** — encapsula os dados de cada livro e converte a avaliação em estrelas via `MapaEstelar`
3. **Função `coletar_links`** — fase 1: percorre todas as páginas e devolve a lista de URLs
4. **Função `coletar_livro`** — fase 2: acessa uma URL, extrai os dados e devolve um objeto `Livro` (com retry)
5. **Bloco principal** — orquestra as duas fases, grava o CSV e garante o encerramento via `finally`

---

## Como Rodar

**Pré-requisitos:** Python 3.11+ e Google Chrome instalados.

A partir da raiz do `selenium-lab`:

```bash
cd 02-coletor-livros

python -m venv .venv
.\.venv\Scripts\activate            # Windows
source .venv/bin/activate           # Linux/macOS

pip install -r requirements.txt
python ColetorLivros.py
```

> O ChromeDriver é resolvido automaticamente pela própria Selenium 4 via Selenium Manager. Ao final da execução, dois arquivos são gerados na pasta: `livros.csv` (os dados) e `coletor.log` (o registro completo da execução).

---

## Saída Esperada

Durante a execução, o terminal e o arquivo de log exibem o progresso em tempo real:

```
2026-05-10 00:10:21 [INFO] Linha: 78 | ==================================================
2026-05-10 00:10:21 [INFO] Linha: 79 | Fase de Coleta de Links
2026-05-10 00:10:22 [INFO] Linha: 45 | Página 1: 20 links coletados (Total: 20)
2026-05-10 00:10:23 [INFO] Linha: 45 | Página 2: 20 links coletados (Total: 40)
...
2026-05-10 00:11:40 [INFO] Linha: 49 | Última página alcançada
2026-05-10 00:11:40 [INFO] Linha: 84 | Total de links coletados: 1000
2026-05-10 00:11:42 [INFO] Linha: 102 | [1/1000] A Light in the Attic
...
```

E o `livros.csv` resultante segue este formato:

```csv
Nome,Preço,Disponibilidade,Avaliação,Link
A Light in the Attic,£51.77,Disponível,3,https://books.toscrape.com/...
Tipping the Velvet,£53.74,Disponível,1,https://books.toscrape.com/...
```

---

## Decisões Técnicas

**Scraping em duas fases (coletar links, depois visitar)**  
Em vez de extrair dados enquanto navega, o coletor primeiro reúne **todas** as URLs e só então as visita uma a uma. Isso separa responsabilidades, reduz o risco de `StaleElementReferenceException` (elementos que ficam obsoletos quando o DOM muda) e torna o fluxo mais previsível e fácil de depurar.

**Logging estruturado no lugar de `print`**  
Os projetos anteriores usavam `print` pra acompanhar a execução. Aqui, o módulo `logging` registra tudo simultaneamente no console **e** num arquivo (`coletor.log`), com timestamp, nível de severidade e número da linha de origem. Isso cria um histórico auditável — essencial quando uma coleta de 1000 itens demora e algo pode falhar no meio.

**Retry automático em `coletar_livro`**  
Falhas de rede e timeouts são inevitáveis em scraping. Em vez de abortar na primeira exceção, a função tenta novamente até `max_tentativas` vezes antes de desistir daquele link e seguir adiante — registrando cada tentativa no log. Um único livro problemático não derruba a coleta inteira.

**Granularidade no tratamento de exceções**  
Cada tipo de falha recebe tratamento próprio: `StaleElementReferenceException` espera e tenta de novo, `TimeoutException` e `NoSuchElementException` acionam retry, e `WebDriverException` (crash mais grave do navegador) interrompe com log de erro. Capturar exceções específicas em vez de um `except` genérico permite reagir de forma adequada a cada cenário.

**Encerramento garantido com `finally`**  
O bloco `finally` assegura que `navegador.quit()` seja chamado **sempre** — mesmo se o usuário interromper com Ctrl+C ou se um erro crítico ocorrer. Sem isso, processos do Chrome ficariam órfãos consumindo memória. No mesmo bloco, um resumo final reporta duração total, livros coletados e erros.

**Avaliação codificada na classe CSS**  
O site representa a nota das estrelas como uma palavra na classe do elemento (`<p class="star-rating Three">`). O código extrai essa palavra com `get_attribute("class").split()[1]` e a traduz para um inteiro via o dicionário `MapaEstelar` — um exemplo de como dados úteis às vezes estão escondidos em atributos, não no texto visível.

---

## O Que Aprendi

- Como estruturar um scraper resiliente que sobrevive a falhas pontuais em vez de quebrar
- A diferença prática entre `print` e `logging` — e por que logging é indispensável em tarefas longas
- O conceito de `StaleElementReferenceException` e por que coletar links antes de visitá-los evita esse problema
- Como implementar lógica de retry com um limite de tentativas
- A importância do `try`/`except`/`finally` pra garantir limpeza de recursos (fechar o navegador) em qualquer cenário
- Como navegar paginação dinâmica detectando e clicando no botão "próxima página" em loop
- Que dados relevantes podem estar codificados em atributos HTML (como a nota nas classes CSS), não só no texto
- Como exportar dados coletados pra um formato estruturado e reaproveitável com o módulo `csv`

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

<sub>Segunda parada do caderno de automação · 2026</sub>

</div>