import requests
import json
from bs4 import BeautifulSoup

#extração
pagina = requests.get('https://forbes.com.br/forbes-money/2026/02/as-10-pessoas-mais-ricas-do-mundo-em-fevereiro-de-2026/')

dados_pagina = BeautifulSoup(pagina.text, 'html.parser')

classe = dados_pagina.find_all('ol', class_="wp-block-list")

#tratamento
lista_bruta = ""
rico = []

for div in classe:
    lista_bruta = div.find_all('li')

for div in lista_bruta:
    texto = div.find('strong').text
    rico.append(texto)

for r in rico:
    print(r)

#carregamento
with open("ricos.json", "w", encoding="utf-8") as arquivo:
    json.dump(rico, arquivo, ensure_ascii=False, indent=4)

with open("ricos.json", "r", encoding="utf-8") as arquivo:
    ricos = json.load(arquivo)


