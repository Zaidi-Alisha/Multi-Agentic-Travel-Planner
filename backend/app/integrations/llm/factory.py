"""Provider factory — selects the active LLM provider from settings.

Gemini when an API key is configured, otherwise the deterministic Echo provider
so the app always runs. Same pattern we'll use for travel-API providers.
"""

from app.core.config import Settings, get_settings
from app.integrations.llm.base import LLMProvider
from app.integrations.llm.echo import EchoProvider
from app.integrations.llm.gemini import GeminiProvider


def create_provider(settings: Settings | None = None) -> LLMProvider:
    """Return the configured provider (Gemini if a key is set, else Echo)."""
    settings = settings or get_settings()
    if settings.gemini_api_key:
        return GeminiProvider(
            api_key=settings.gemini_api_key,
            model=settings.gemini_model,
            fast_model=settings.gemini_fast_model,
        )
    return EchoProvider()
