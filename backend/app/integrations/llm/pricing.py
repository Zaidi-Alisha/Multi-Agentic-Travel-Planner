"""LLM cost estimation.

A small per-model price table (USD per 1M tokens) used to estimate the cost of a
run for monitoring/analytics. Prices are approximate and centralized here so they
are easy to update; unknown models fall back to a conservative default.
"""

from __future__ import annotations

# USD per 1,000,000 tokens: (prompt, completion).
_PRICES: dict[str, tuple[float, float]] = {
    "gemini-2.5-pro": (1.25, 10.0),
    "gemini-2.5-flash": (0.30, 2.50),
    "gemini-1.5-pro": (1.25, 5.0),
    "gemini-1.5-flash": (0.075, 0.30),
}
_DEFAULT = (1.25, 10.0)


def estimate_cost_usd(model: str, prompt_tokens: int, completion_tokens: int) -> float:
    """Estimate the USD cost of a call from its token counts."""
    prompt_price, completion_price = _PRICES.get(model, _DEFAULT)
    cost = (prompt_tokens / 1_000_000) * prompt_price + (
        completion_tokens / 1_000_000
    ) * completion_price
    return round(cost, 6)
