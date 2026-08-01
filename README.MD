# 📚 Book Scraper - Books to Scrape

Script em Python para extrair dados de livros do site [books.toscrape.com](https://books.toscrape.com/), um site de testes voltado para prática de web scraping.

## 🎯 O que o script faz

- Faz uma requisição HTTP para a página inicial do site
- Localiza todos os livros listados na página usando `BeautifulSoup`
- Extrai, para cada livro:
  - Posição na listagem
  - Título
  - Avaliação (rating em estrelas)
  - Preço
  - Link para a página do produto
- Exibe os dados no terminal
- Organiza os dados extraídos em um `DataFrame` do `pandas`

## 🛠️ Tecnologias utilizadas

- **Python 3**
- [`urllib`](https://docs.python.org/3/library/urllib.html) — requisição HTTP
- [`BeautifulSoup4`](https://www.crummy.com/software/BeautifulSoup/) — parsing de HTML
- [`pandas`](https://pandas.pydata.org/) — organização dos dados em tabela

## 📦 Instalação

Clone o repositório e instale as dependências:

```bash
git clone <url-do-repositorio>
cd <nome-do-repositorio>
pip install beautifulsoup4 pandas
```

## ▶️ Como usar

Execute o script diretamente:

```bash
python scraper.py
```

A saída no terminal mostrará os dados de cada livro encontrado na página, seguidos de uma tabela consolidada gerada pelo `pandas`.

## 📋 Exemplo de saída

```
posicao do produto: 1
Título: A Light in the Attic
Avaliação: Three
Preço: £51.77
Link: https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html
-------------------------------------------------------------------------------------------
...
20

    posicao                 titulo avaliacao   preco                                               link
0          1  A Light in the Attic     Three  £51.77  https://books.toscrape.com/catalogue/...
1          2                  Tipping...
```

## 🚀 Possíveis melhorias

- [ ] Converter a avaliação textual (`One`, `Two`, `Three`...) em valor numérico
- [ ] Paginar automaticamente por todas as páginas do catálogo (`page-2.html`, `page-3.html`, ...)
- [ ] Exportar os dados extraídos para `.csv` ou `.xlsx`
- [ ] Adicionar tratamento de erros para requisições

## ⚠️ Aviso

Este projeto utiliza o [books.toscrape.com](https://books.toscrape.com/), um site criado especificamente para prática de scraping, sem restrições de uso. Ao aplicar scraping em outros sites, sempre verifique o arquivo `robots.txt` e os termos de uso.

## 📄 Licença

Este projeto está sob a licença MIT.
