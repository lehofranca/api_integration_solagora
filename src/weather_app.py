import requests

def get_weather(city:str):
    """
    Consulta a API externa de Clima.
    """
    
    url = f"https://fakeapi.com.br/weather/{city}"
    response = requests.get(url)
    
    if response.status_code != 200:
        raise Exception ("Erro ao consultar a API externa.")
    
    return response.json()