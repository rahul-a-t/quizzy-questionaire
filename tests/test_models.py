from app import is_model_available

def test_model_available_mocked(mocker):
    mocker.patch(
        "app.list_ollama_models",
        return_value=["phi3:mini", "mistral", "llama3"]
    )

    assert is_model_available("phi3:mini") is True
    assert is_model_available("llama3") is True
    assert is_model_available("nonexistent") is False
