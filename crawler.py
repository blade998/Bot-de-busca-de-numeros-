import requests
from bs4 import BeautifulSoup
import re 


listas_de_numeros = []
outros_links = []

url = 'https://django-anuncios.solyd.com.br/'

response = requests.get(url)


html = response.text
soup = BeautifulSoup(html, 'html.parser')
links = soup.find_all("a")

for link in links:
    href = link.get("href")
    
    
    if href:
       outros_links.append(href)
        



numeros = []
for outro in outros_links:
    url = f'https://django-anuncios.solyd.com.br/{outro}'
    response = requests.get(url)
    html = response.text
    soup = BeautifulSoup(html, 'html.parser')
    texto = soup.get_text()
    newnumber = re.findall(r"\(?\d{2}\)?\s?\d{4,5}-?\d{4}", texto)
    if newnumber:
     numeros.append(newnumber)
    
print(numeros)


# Script pra pegar numeros de um  site especifico 