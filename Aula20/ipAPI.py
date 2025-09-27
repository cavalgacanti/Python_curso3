import requests

def consultar_geolocalizacao(ip=""):
    # Se o IP nao for informado, usara o IP publico
    url = f"https://ipapi.co/{ip}/json/"
    # Fazendo a requisicao GET
    resposta = requests.get(url)
    
    if resposta.status_code == 200:
        dados = resposta.json()
        print(f"IP: {dados['ip']}")
        print(f"País: {dados['country_name']}")
        print(f"Cidade: {dados.get('city', 'Não disponível')}")
        print(f"Latitude: {dados.get('latitude', 'Não disponível')}")
        print(f"Longitude: {dados.get('longitude', 'Não disponível')}")
    else:
        print(f"Erro ao consultar o IP. Status: {resposta.status_code}")
        
consultar_geolocalizacao()