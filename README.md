
- `src/` → código principal  
- `tests/` → testes unitários e de integração simulando a API  

---

## ⚡ Funcionalidade

O arquivo `weather_app.py` contém a função `get_weather(city: str)` que:

- Consulta uma API externa de clima via HTTP GET  
- Retorna dados do clima (cidade, temperatura e status)  
- Lança exceção se a API retornar erro  

---

## ✅ Testes Automatizados

- **Teste de sucesso**: simula resposta 200 da API com dados de clima  
- **Teste de falha**: simula erro 500 e verifica se a exceção é levantada corretamente  

**Mocking** com `unittest.mock` evita chamadas reais à API, garantindo testes rápidos e isolados.

---

## 🛠️ Como rodar os testes

1. Instale as dependencias:

```bash
pip install pytest pytest-cov


2. Execute todos os testes:

pytest -v tests/

3. Verifique cobertura de testes:

pytest --cov=src tests/

Exemplo de uso:

from src.weather_app import get_weather

try:
    data = get_weather("São Paulo")
    print(f"Clima em {data['city']}: {data['temperature']}°C, {data['status']}")
except Exception as e:
    print(str(e))