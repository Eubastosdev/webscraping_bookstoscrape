from urllib.request import Request, urlopen
from bs4 import BeautifulSoup
import pandas as pd

url = 'https://books.toscrape.com/'

headers = {
    'User-Agent': 'Mozilla/5.0'
}

req = Request(url, headers=headers)

with urlopen(req) as response:
    html = response.read()

soup = BeautifulSoup(html, 'html.parser')

livros = soup.find_all('article', class_='product_pod')

dados_livros = []

if not livros:
    print("Livro não encontrado")
else:
    for indice, livro in enumerate(livros):
        titulo = livro.find('h3').find('a')['title']
        avaliacao = livro.find('p', class_='star-rating')['class'][1]
        preco = livro.find('p', class_='price_color').get_text(strip=True)
        link = 'https://books.toscrape.com/catalogue/' + livro.find('a')['href']

        dados_livros.append({
            'posicao': indice + 1,
            'titulo': titulo,
            'avaliacao': avaliacao,
            'preco': preco,
            'link': link
        })

        print(f"posicao do produto: {indice + 1}")
        print(f"Título: {titulo}")
        print(f"Avaliação: {avaliacao}")
        print(f"Preço: {preco}")
        print(f"Link: {link}")
        print("-------------------------------------------------------------------------------------------")

print(len(livros))

tabela = pd.DataFrame(dados_livros)
print(tabela)


relatorio = tabela.to_excel("relatorio_livros.xlsx",index=False)