# Secure RAG Firewall Backend

This folder contains the initial FastAPI foundation for the Secure RAG Firewall project.

## Local Ollama Integration

- The local LLM integration uses Ollama over HTTP at http://127.0.0.1:11434.
- Install Ollama locally and pull the models you want to use before invoking the inference endpoints.
- Supported model keys are: gemma3, qwen3, llama3.1, deepseek-r1.

## Structure

- app/core: configuration, logging, and exception handling
- app/api/v1: versioned API routes
- app/schemas: Pydantic models
- app/dependencies: shared dependency injection helpers
