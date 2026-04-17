import requests

url = 'https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL'

resposta = requests.get(url)
dados = resposta.json()

dolar = dados['USDBRL']
euro = dados['EURBRL']
btc = dados['BTCBRL']

print(" DÓLAR")
print(f"Valor: {dolar['bid']}")

print("\n EURO")
print(f"Valor: {euro['bid']}")

print("\n BITCOIN")
print(f"Valor: {btc['bid']}")
