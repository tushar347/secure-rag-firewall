from app.services.ollama_service import OllamaService


def test_select_model_prefers_installed_supported_model() -> None:
    service = OllamaService(base_url="http://127.0.0.1:11434", timeout_seconds=5)

    selected = service.select_model(None, installed_names=["qwen3:latest", "gemma3:latest"])

    assert selected == "qwen3:latest"
