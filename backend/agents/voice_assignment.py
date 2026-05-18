"""
WAR ROOM — Voice Assignment
Maps each agent's voice_style (set by the Scenario Analyst) to a concrete
voice name for the active provider.

Provider routing:
  Speechmatics active → Speechmatics voice names (e.g. "sarah", "theo")
  Compatibility fallbacks are retained only if an older backend is forced.
"""

from __future__ import annotations

import logging
from config.constants import (
    SPEECHMATICS_VOICE_POOL,
    SPEECHMATICS_VOICE_STYLE_MAP,
    NOVA_VOICE_POOL,
    NOVA_VOICE_STYLE_MAP,
    GEMINI_VOICE_POOL,
    GEMINI_VOICE_STYLE_MAP,
)

logger = logging.getLogger(__name__)


def _get_style_map_and_pool() -> tuple[dict[str, list[str]], list[str]]:
    """
    Return (style_map, full_voice_pool) for the currently active provider.
    Falls back to a compatibility pool only if an older backend is forced.
    """
    from config.settings import get_settings
    settings = get_settings()

    if settings.voice_backend == "livekit_speechmatics":
        return SPEECHMATICS_VOICE_STYLE_MAP, SPEECHMATICS_VOICE_POOL

    # Compatibility path for any older forced backend.
    return NOVA_VOICE_STYLE_MAP, NOVA_VOICE_POOL


def assign_voices(agents: list[dict]) -> dict[str, str]:
    """
    Takes the agent list from the Scenario Analyst output.
    Returns a dict of { role_key: voice_name }.

    The Scenario Analyst sets each agent's voice_style
    ("authoritative", "warm", "clipped", "measured", "urgent", "calm", "aggressive").
    This function maps each style to the best available voice for the active
    provider. For very small physical voice pools, uniqueness is best-effort
    once the provider's available voices are exhausted.

    Args:
        agents: List of agent config dicts with 'role_key' and 'voice_style'.

    Returns:
        Dict mapping role_key → voice_name.
    """
    style_map, full_pool = _get_style_map_and_pool()
    assigned: dict[str, str] = {}
    used_voices: set[str] = set()

    for agent in agents:
        role_key = agent.get("role_key", "unknown")
        style = agent.get("voice_style", "measured")

        # First try preferred candidates for this style
        candidates = style_map.get(style, style_map.get("measured", []))
        voice_found = False
        for voice in candidates:
            if voice not in used_voices:
                assigned[role_key] = voice
                used_voices.add(voice)
                voice_found = True
                break

        if voice_found:
            continue

        remaining = [v for v in full_pool if v not in used_voices]
        if remaining:
            fallback = remaining[0]
            assigned[role_key] = fallback
            used_voices.add(fallback)
            logger.warning(
                f"Fallback voice for {role_key}: {fallback} "
                f"(preferred style '{style}' fully used)"
            )
            continue

        reused = candidates[0] if candidates else full_pool[0]
        assigned[role_key] = reused
        logger.warning(
            f"Reusing voice for {role_key}: {reused} "
            f"(provider voice pool exhausted at {len(full_pool)} voices)"
        )

    logger.info(f"Voice assignments: {assigned}")
    return assigned
