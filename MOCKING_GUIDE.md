# 📘 Mocking Guide — Testes com Mocks e Stubs

## 🚀 O que é Mock?
Mock é uma técnica para **simular comportamentos de dependências externas** sem realmente chamá-las.  

Em APIs, usamos mocks para evitar:
- 💰 **Custo de requisições** (APIs pagas ou limitadas)  
- 🌐 **Instabilidade de rede**  
- ❌ **Falhas externas** que poderiam quebrar os testes  
- 🕒 **Lentidão**, já que chamadas reais podem demorar segundos  

---

## 🌦️ Exemplo: API de Clima (Weather App)

### Função real (`weather_app.py`)
```python
import requests

def get_weather(city: str):
    url = f"https://fakeapi.com.br/weather/{city}"
    response = requests.get(url)

    if response.status_code != 200:
        raise Exception("Erro ao consultar a API externa.")

    return response.json()

    --


Testes com Mock (test_app.py):

import pytest
from unittest.mock import patch
from weather_app import get_weather

# Caso de sucesso
@patch("weather_app.requests.get")
def test_get_weather_success(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "city": "São Paulo",
        "temperature": 25,
        "status": "sunny"
    }

    result = get_weather("São Paulo")
    assert result["status"] == "sunny"
    assert result["temperature"] == 25

# Caso de falha
@patch("weather_app.requests.get")
def test_get_weather_failure(mock_get):
    mock_get.return_value.status_code = 500
    with pytest.raises(Exception, match="Erro ao consultar a API externa."):
        get_weather("São Paulo")

--


🍕 Exemplo: Pizzaria (FastAPI)

Função real (pizzaria_app.py):


from fastapi import FastAPI, HTTPException

app = FastAPI()
pizzas = []

@app.post("/pizza")
def add_pizza(name: str, price: float):
    if not name or price <= 0:
        raise HTTPException(status_code=400, detail="Dados inválidos")
    pizza = {"name": name, "price": price}
    pizzas.append(pizza)
    return pizza

@app.get("/pizza")
def list_pizzas():
    return pizzas

--

Testes com Mock:

import pytest
from unittest.mock import patch
from fastapi.testclient import TestClient
from pizzaria_app import app

client = TestClient(app)

# Mockando lista de pizzas
@patch("pizzaria_app.pizzas", [{"name": "Mussarela", "price": 40.0}])
def test_list_pizzas():
    response = client.get("/pizza")
    assert response.status_code == 200
    assert response.json()[0]["name"] == "Mussarela"

# Mockando erro de inserção
def test_add_pizza_invalid():
    response = client.post("/pizza", params={"name": "", "price": -5})
    assert response.status_code == 400

--


✅ Benefícios de usar Mock:

⚡ Testes mais rápidos

💰 Redução de custos (APIs pagas)

🛡 Estabilidade garantida (sem flutuações de rede)

🎯 Simulação de cenários variados (sucesso, falha, timeout, etc.)
