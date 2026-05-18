"""
Speechmatics + LiveKit voice worker for WAR ROOM.

This follows the Speechmatics LiveKit quickstart shape:
  - Speechmatics STT
  - OpenAI LLM
  - Speechmatics TTS
  - Silero VAD

Run separately from the FastAPI backend when voice interaction is required.
"""

from __future__ import annotations

import os

from dotenv import load_dotenv
from livekit import agents
from livekit.agents import Agent, AgentSession, RoomInputOptions
from livekit.plugins import openai, silero, speechmatics
from livekit.plugins.speechmatics import TurnDetectionMode


load_dotenv(".env.local")
load_dotenv(".env")


def _speechmatics_turn_mode() -> TurnDetectionMode:
    mode = (os.getenv("SPEECHMATICS_TURN_DETECTION_MODE", "SMART_TURN") or "SMART_TURN").upper()
    return getattr(TurnDetectionMode, mode, TurnDetectionMode.SMART_TURN)


class WarRoomVoiceAgent(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions=(
                "You are the live voice runtime for WAR ROOM. "
                "Be concise, direct, and operationally useful."
            )
        )


async def entrypoint(ctx: agents.JobContext):
    await ctx.connect()

    stt = speechmatics.STT(
        turn_detection_mode=_speechmatics_turn_mode(),
    )
    llm = openai.LLM(
        model=os.getenv("OPENAI_AGENT_MODEL", "gpt-4o-mini"),
    )
    tts = speechmatics.TTS(
        voice=os.getenv("SPEECHMATICS_DEFAULT_VOICE", "sarah"),
    )
    vad = silero.VAD.load()

    session = AgentSession(
        stt=stt,
        llm=llm,
        tts=tts,
        vad=vad,
    )

    await session.start(
        room=ctx.room,
        agent=WarRoomVoiceAgent(),
        room_input_options=RoomInputOptions(),
    )

    await session.generate_reply(
        instructions="Say a short hello and ask for the crisis brief."
    )


if __name__ == "__main__":
    agents.cli.run_app(
        agents.WorkerOptions(entrypoint_fnc=entrypoint),
    )
