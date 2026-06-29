"""Single choke-point for every LLM call (via Ollama).

Filled in at Step 3. All model access goes through this one module so the model
name is swappable from .env (LLM_MODEL=qwen3:8b by default, but also
llama3.1:8b, mistral, gemma2:9b, ...) without touching any other file.
"""

# TODO (Step 3): implement generate(prompt) -> str using the Ollama client,
#                reading OLLAMA_HOST, LLM_MODEL, LLM_TEMPERATURE from .env.
