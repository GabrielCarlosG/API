import requests 

url = 'https://api.bcb.gov.br/dados/serie/bcdata.sgs.1/dados'
_datainicial ='19/12/2026'
_datafinal ='20/12/2026'
params={'dataInicial': _datainicial,'dataFinal':_datafinal}
r = requests.get(url, params=params, timeout=10)
print(r.url)
print(r.json())

if r.status_code == 200:
    print("Requisição bem-sucedida!")
elif r.status_code == 404:
    print("Recurso não encontrado.")
    print("Verifique o período de datas. O BCB não possui dados para o período solicitado.")
else:
    print(r.text[:30])
