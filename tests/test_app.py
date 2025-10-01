
import pytest
from unittest.mock import patch
from weather_app import get_weather

@patch("weather_app.requests.get")
def test_get_weather_success(mock_get):
    
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "city": "São Paulo",
        "temperature": 25,
        "status": "sunny"
    }
    
    result = get_weather("São Paulo")
    assert result ["status"] == "sunny"
    assert result ["temperature"] == 25
    
    
    # Caso de falha (API retorna erro)
    
@patch("weather_app.requests.get")
def test_get_weather_failure(mock_get):
    mock_get.return_value.status_code = 500
        
        # Aqui verificamos se a execução da função é realmente lançada
    with pytest.raises(Exception, match="Erro ao consultar a API externa."):
            get_weather("São Paulo")
        