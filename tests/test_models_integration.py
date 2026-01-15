import pytest
import requests
from app import list_ollama_models

def ollama_running():
    try:
        requests.get("http://localhost:11434", timeout=2)
        return True
    except Exception:
        return False


@pytest.mark.skipif(
    not ollama_running(),
    reason="Ollama is not running"
)
def test_ollama_models_exist():
    models = list_ollama_models()

    assert isinstance(models, list)
    assert len(models) > 0
