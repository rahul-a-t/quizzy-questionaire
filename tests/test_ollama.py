import requests
from app import ollama

def test_ollama_timeout(mocker):
    mocker.patch(
        "requests.post",
        side_effect=requests.exceptions.ReadTimeout
    )

    response = ollama("test prompt", retries=1, timeout=1)

    assert response == "[ERROR: Ollama timeout]"
