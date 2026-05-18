"""
WAR ROOM — OpenAI model provider for hackathon submission builds.

This project now presents a single LLM stack:
  - OpenAI for reasoning and text generation
  - Speechmatics + LiveKit for voice I/O
"""

from __future__ import annotations

import asyncio
import logging

logger = logging.getLogger(__name__)

_active_provider = "openai"


def get_active_provider() -> str:
    """Return the active text-model provider name."""
    return _active_provider


def is_aws_active() -> bool:
    """Legacy compatibility shim for older call sites."""
    return False


def mark_provider_failed(reason: str = "") -> None:
    """Legacy compatibility shim retained for older call sites."""
    if reason:
        logger.warning("[PROVIDER] OpenAI request failed: %s", reason)


async def check_provider_on_startup() -> str:
    """Validate that the configured OpenAI client surface is present."""
    from config.settings import get_settings

    settings = get_settings()
    if settings.openai_api_key:
        logger.info(
            "[PROVIDER] Active: OpenAI (agent=%s, scenario=%s)",
            settings.openai_agent_model,
            settings.openai_scenario_model,
        )
    else:
        logger.warning("[PROVIDER] OPENAI_API_KEY not configured")
    return _active_provider


def get_text_client(model_type: str = "agent") -> tuple:
    """Return an OpenAI-compatible client and model id."""
    from openai import OpenAI
    from config.settings import get_settings

    settings = get_settings()
    model_map = {
        "agent": settings.openai_agent_model,
        "scenario": settings.openai_scenario_model,
        "fast": settings.openai_fast_model,
        "vision": settings.openai_vision_model,
    }
    client = OpenAI(
        api_key=settings.openai_api_key,
        base_url=settings.openai_base_url,
        timeout=60.0,
        max_retries=2,
    )
    return client, model_map.get(model_type, settings.openai_agent_model)


async def run_text_llm(
    messages: list[dict],
    model_type: str = "agent",
    call_timeout: float = 75.0,
    **kwargs,
):
    """Run a chat completion against the configured OpenAI endpoint."""
    client, model = get_text_client(model_type)

    return await asyncio.wait_for(
        asyncio.to_thread(
            client.chat.completions.create,
            model=model,
            messages=messages,
            **kwargs,
        ),
        timeout=call_timeout,
    )


def get_voice_model(voice: str | None = None):
    """Compatibility shim: Speechmatics runtime is represented in session metadata."""
    _ = voice
    return None
